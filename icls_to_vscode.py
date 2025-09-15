import json
import os
import sys
import xml.etree.ElementTree as ET
from importlib import import_module

from jb_to_vscode_mapping import UI_COLOR_TO_VSCODE, font_type_to_vscode, get_scope_for_jb_name, CONSOLE_ATTR_TO_TERMINAL


def parse_icls(icls_path: str):
    tree = ET.parse(icls_path)
    root = tree.getroot()
    colors = {}
    token_attrs = {}

    # colors
    colors_node = root.find('colors')
    if colors_node is not None:
        for opt in colors_node.findall('option'):
            name = opt.get('name')
            value = opt.get('value')
            if name and value:
                colors[name] = value.upper()

    # attributes
    attributes_node = root.find('attributes')
    if attributes_node is not None:
        for opt in attributes_node.findall('option'):
            name = opt.get('name')
            if name is None:
                continue
            base = opt.get('baseAttributes')
            value_node = opt.find('value')
            entry = {
                'FOREGROUND': None,
                'BACKGROUND': None,
                'FONT_TYPE': 0,
                'EFFECT_TYPE': None,
                'EFFECT_COLOR': None,
                'base': base,
            }
            if value_node is not None:
                for vopt in value_node.findall('option'):
                    on = vopt.get('name')
                    ov = vopt.get('value')
                    if on == 'FOREGROUND':
                        entry['FOREGROUND'] = ov
                    elif on == 'BACKGROUND':
                        entry['BACKGROUND'] = ov
                    elif on == 'FONT_TYPE' and ov is not None:
                        try:
                            entry['FONT_TYPE'] = int(ov)
                        except Exception:
                            entry['FONT_TYPE'] = 0
                    elif on == 'EFFECT_TYPE':
                        entry['EFFECT_TYPE'] = ov
                    elif on == 'EFFECT_COLOR':
                        entry['EFFECT_COLOR'] = ov
            token_attrs[name] = entry

    return colors, token_attrs


def pick_scope(jb_name: str) -> str | None:
    return get_scope_for_jb_name(jb_name)


def icls_to_vscode_theme(icls_path: str) -> dict:
    # Ensure colorSchemeTool is imported with its working directory set so
    # its top-level load_default_attributes('DefaultColorSchemesManager.xml') succeeds.
    script_dir = os.path.dirname(__file__)
    default_path = os.path.join(script_dir, 'DefaultColorSchemesManager.xml')
    prev_cwd = os.getcwd()
    try:
        os.chdir(script_dir)
        cst = import_module('colorSchemeTool')
    finally:
        os.chdir(prev_cwd)
    # Also load defaults with an absolute path to be safe
    try:
        cst.load_default_attributes(default_path)
    except Exception:
        pass

    colors_map, attrs = parse_icls(icls_path)

    # Build colors section
    colors_out = {}
    for jb_color, val in colors_map.items():
        vsc_key = UI_COLOR_TO_VSCODE.get(jb_color)
        if vsc_key and val and val != '#IGNORE_COLOR':
            if not val.startswith('#'):
                val = '#' + val
            hexval = val.upper()
            if isinstance(vsc_key, (list, tuple)):
                for k in vsc_key:
                    colors_out[k] = hexval
            else:
                colors_out[vsc_key] = hexval

    # Pull console attribute colors into terminal ANSI colors
    for jb_attr, entry in (attrs or {}).items():
        term_key = CONSOLE_ATTR_TO_TERMINAL.get(jb_attr)
        if not term_key:
            continue
        fg = entry.get('FOREGROUND')
        if fg and fg != '#IGNORE_COLOR':
            colors_out[term_key] = ('#' + fg) if not fg.startswith('#') else fg

    # Build tokenColors
    token_colors = []
    for jb_name, entry in attrs.items():
        scope = pick_scope(jb_name)
        if not scope:
            continue
        settings = {}
        fg = entry.get('FOREGROUND')
        bg = entry.get('BACKGROUND')
        ft = entry.get('FONT_TYPE') or 0
        effect_type = entry.get('EFFECT_TYPE')
        effect_color = entry.get('EFFECT_COLOR')

        if fg and fg != '#IGNORE_COLOR':
            settings['foreground'] = ('#' + fg) if not fg.startswith('#') else fg
        if bg and bg != '#IGNORE_COLOR':
            settings['background'] = ('#' + bg) if not bg.startswith('#') else bg

        fontStyle = font_type_to_vscode(ft)
        # Underline in JetBrains is EFFECT_TYPE == 1
        if effect_type == '1' and effect_color:
            fontStyle = (fontStyle + ' ' if fontStyle else '') + 'underline'
        if fontStyle:
            settings['fontStyle'] = fontStyle

        if settings:
            token_colors.append({
                'scope': scope,
                'settings': settings,
            })

    name = os.path.splitext(os.path.basename(icls_path))[0]
    theme = {
        '$schema': 'vscode://schemas/color-theme',
        'name': name,
        'colors': colors_out,
        'tokenColors': token_colors,
    }
    return theme


def _append_icls_tokencolors(base_token_colors, icls_token_colors):
    """Append ICLS token color rules to the end of base token colors so they override earlier ones.
    VS Code applies tokenColors top-to-bottom, so later rules take precedence.
    """
    if not isinstance(base_token_colors, list):
        base_token_colors = []
    return list(base_token_colors) + list(icls_token_colors or [])


def merge_with_base(base_theme_path: str, icls_theme: dict, icls_name: str) -> dict:
    with open(base_theme_path, 'r', encoding='utf-8') as f:
        try:
            base = json.load(f)
        except Exception as e:
            raise SystemExit(f"Failed to read base theme JSON '{base_theme_path}': {e}")

    merged = {}

    # Preserve all base keys by default
    merged.update(base)

    # Ensure top-level known sections exist
    merged_colors = dict(base.get('colors', {}))
    merged_token_colors = list(base.get('tokenColors', []) or [])

    # Overlay ICLS colors
    for k, v in (icls_theme.get('colors') or {}).items():
        merged_colors[k] = v

    # Append ICLS token colors to override earlier ones
    merged_token_colors = _append_icls_tokencolors(merged_token_colors, icls_theme.get('tokenColors'))

    merged['colors'] = merged_colors
    merged['tokenColors'] = merged_token_colors

    # Preserve base $schema if present; otherwise keep ICLS default
    if '$schema' not in merged and '$schema' in icls_theme:
        merged['$schema'] = icls_theme['$schema']

    # Update the name to reflect the ICLS input file (do not alter base 'type' or other metadata)
    merged['name'] = icls_name

    return merged


def main():
    # Args: icls_to_vscode.py [--base base.json] <input.icls> [output.json]
    args = sys.argv[1:]
    if not args:
        print('Usage: icls_to_vscode.py [--base base.json] <input.icls> [output.json]')
        sys.exit(1)

    base_path = None
    pos = []
    i = 0
    while i < len(args):
        a = args[i]
        if a == '--base':
            if i + 1 >= len(args):
                print('Error: --base requires a file path')
                sys.exit(1)
            base_path = args[i + 1]
            i += 2
            continue
        elif a in ('-h', '--help'):
            print('Usage: icls_to_vscode.py [--base base.json] <input.icls> [output.json]')
            sys.exit(0)
        else:
            pos.append(a)
            i += 1

    if len(pos) < 1 or len(pos) > 2:
        print('Usage: icls_to_vscode.py [--base base.json] <input.icls> [output.json]')
        sys.exit(1)

    inp = pos[0]
    if not os.path.exists(inp):
        print(f'Input not found: {inp}')
        sys.exit(1)

    outp = pos[1] if len(pos) == 2 else os.path.splitext(inp)[0] + '.json'

    icls_name = os.path.splitext(os.path.basename(inp))[0]
    icls_theme = icls_to_vscode_theme(inp)

    if base_path:
        if not os.path.exists(base_path):
            print(f'Base theme not found: {base_path}')
            sys.exit(1)
        final_theme = merge_with_base(base_path, icls_theme, icls_name)
    else:
        final_theme = icls_theme

    with open(outp, 'w', encoding='utf-8') as f:
        json.dump(final_theme, f, indent=2)
    print(f'Wrote VS Code theme: {outp}')


if __name__ == '__main__':
    main()
