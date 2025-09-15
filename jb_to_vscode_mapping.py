"""
JetBrains -> VS Code mapping for syntax token scopes.

This mapping inverts the VS Code -> JetBrains mapping used elsewhere in the repo.
Keys are JetBrains attribute IDs as they appear in .icls files.
Values are VS Code TextMate scopes (or arrays of scopes, but we prefer a single best match).

Note: This is a starter mapping focused on common tokens. Extend as needed.
"""

JB_TO_VSCODE_SCOPE = {
    # Core defaults
    "DEFAULT_KEYWORD": "keyword",
    "DEFAULT_LINE_COMMENT": "comment.line",
    "DEFAULT_BLOCK_COMMENT": "comment.block",
    "DEFAULT_DOC_COMMENT": "comment.documentation",
    "DEFAULT_STRING": "string",
    "DEFAULT_NUMBER": "constant.numeric",
    "DEFAULT_OPERATION_SIGN": "keyword.operator",
    "DEFAULT_BRACES": "punctuation",
    "DEFAULT_BRACKETS": "punctuation",
    "DEFAULT_PARENTHS": "punctuation",
    "DEFAULT_COMMA": "punctuation",
    "DEFAULT_SEMICOLON": "punctuation",
    "DEFAULT_DOT": "punctuation",
    "DEFAULT_IDENTIFIER": "variable",
    "DEFAULT_CONSTANT": "constant",
    "DEFAULT_LOCAL_VARIABLE": "variable",
    "DEFAULT_GLOBAL_VARIABLE": "variable.other.global",
    "DEFAULT_FUNCTION_DECLARATION": "entity.name.function",
    "DEFAULT_FUNCTION_CALL": "support.function",
    "DEFAULT_PARAMETER": "variable.parameter",
    "DEFAULT_CLASS_NAME": "entity.name",
    "DEFAULT_INTERFACE_NAME": "entity.name",
    "DEFAULT_INSTANCE_METHOD": "entity.name.function",
    "DEFAULT_INSTANCE_FIELD": "variable.other.member",
    "DEFAULT_STATIC_METHOD": "entity.name.function",
    "DEFAULT_STATIC_FIELD": "variable.other.constant",
    "DEFAULT_VALID_STRING_ESCAPE": "constant.character.escape",
    "DEFAULT_INVALID_STRING_ESCAPE": "invalid",
    "DEFAULT_PREDEFINED_SYMBOL": "support.type",
    "DEFAULT_METADATA": "meta.tag",
    "DEFAULT_TAG": "punctuation.definition.tag",
    "DEFAULT_ATTRIBUTE": "entity.other.attribute-name",

    # Java-specific samples
    "JAVA_LINE_COMMENT": "comment.line",
    "JAVA_BLOCK_COMMENT": "comment.block",
    "JAVA_DOC_COMMENT": "comment.documentation",
    "JAVA_KEYWORD": "keyword",
    "JAVA_NUMBER": "constant.numeric",
    "JAVA_STRING": "string",
    "JAVA_OPERATION_SIGN": "keyword.operator",
    "JAVA_VALID_STRING_ESCAPE": "constant.character.escape",
    "JAVA_INVALID_STRING_ESCAPE": "invalid",

    # XML/HTML basics
    "XML_TAG": "punctuation.definition.tag",
    "XML_ATTRIBUTE_NAME": "entity.other.attribute-name.localname.xml",
    "XML_TAG_NAME": "entity.name.tag.xml",
    "XML_ATTRIBUTE_VALUE": "string.quoted.double",
    "XML_ENTITY_REFERENCE": "constant.character.entity",
    "HTML_COMMENT": "comment.block.html",
    "HTML_TAG": "punctuation.definition.tag",
    "HTML_TAG_NAME": "entity.name.tag",
    "HTML_ATTRIBUTE_NAME": "entity.other.attribute-name.html",

    # CSS basics
    "CSS.COMMENT": "comment.block.css",
    "CSS.PROPERTY_NAME": "support.type.property-name",
    "CSS.PROPERTY_VALUE": "meta.property-value.css",
    "CSS.TAG_NAME": "entity.name.tag.css",
    "CSS.NUMBER": "constant.numeric.css",
    "CSS.FUNCTION": "support.function.misc.css",
    "CSS.URL": "variable.parameter.misc.css",
    # --- Go language (augment common cases) ---
    "GO_EXPORTED_FUNCTION": "entity.name.function",
    "GO_EXPORTED_FUNCTION_CALL": "support.function",
    "GO_LOCAL_FUNCTION": "entity.name.function",
    "GO_LOCAL_FUNCTION_CALL": "support.function",
    "GO_LOCAL_VARIABLE": "variable",
    "GO_PACKAGE_LOCAL_VARIABLE": "variable",
    "GO_PACKAGE_EXPORTED_VARIABLE": "variable",
    "GO_IDENTIFIER": "variable",
    "GO_FUNCTION_PARAMETER": "variable.parameter",
    "GO_STRING": "string",
    "GO_TYPE_SPECIFICATION": "entity.name.type",
    "GO_STRUCT_EXPORTED_MEMBER": "variable.other.member",
    "GO_STRUCT_LOCAL_MEMBER": "variable.other.member",
    "GO_METHOD_RECEIVER": "variable.parameter",
    "GO_LOCAL_CONSTANT": "constant",
    "GO_PACKAGE_LOCAL_CONSTANT": "constant",
    "GO_PACKAGE_EXPORTED_CONSTANT": "constant",
    "GO_PACKAGE_EXPORTED_INTERFACE": "entity.name.type",
    "GO_PACKAGE_EXPORTED_STRUCT": "entity.name.type",
}

UI_COLOR_TO_VSCODE = {
    # Editor/UI colors mapping (partial; extend as needed)
    # JetBrains color name -> VS Code workbench color id
    "CARET_COLOR": "editorCursor.foreground",
    "SELECTION_BACKGROUND": "editor.selectionBackground",
    "SELECTION_FOREGROUND": "editor.selectionForeground",
    "CARET_ROW_COLOR": "editor.lineHighlightBackground",
    "GUTTER_BACKGROUND": "editorGutter.background",
    "WHITESPACES": "editorWhitespace.foreground",
    "INDENT_GUIDE": "editorIndentGuide.background",
    "SELECTED_INDENT_GUIDE": "editorIndentGuide.activeBackground",
    "LINE_NUMBERS_COLOR": "editorLineNumber.foreground",
    "RIGHT_MARGIN_COLOR": "editorRuler.foreground",
    "METHOD_SEPARATORS_COLOR": "editor.lineHighlightBorder",  # best effort
    "NOTIFICATION_BACKGROUND": "notifications.background",
    "READONLY_FRAGMENT_BACKGROUND": "editor.rangeHighlightBackground",  # best effort
    "ADDED_LINES_COLOR": "editorGutter.addedBackground",
    "MODIFIED_LINES_COLOR": "editorGutter.modifiedBackground",
    # Some DIFF_* are closer to diff editor/overview colors
    "DIFF_INSERTED": ["diffEditor.insertedTextBackground", "editorOverviewRuler.addedForeground"],
    "DIFF_DELETED": ["diffEditor.removedTextBackground", "editorOverviewRuler.deletedForeground"],
    "DIFF_MODIFIED": ["diffEditor.unchangedRegionBackground", "editorOverviewRuler.modifiedForeground"],
    "DIFF_CONFLICT": ["mergeEditor.conflict.unhandled.background", "editorOverviewRuler.errorForeground"],
    "DIFF_UNKNOWN": "editorOverviewRuler.infoForeground",
    # Console background often used as global background in ICLS; also map to terminal
    "CONSOLE_BACKGROUND_KEY": ["editor.background", "terminal.background"],
}

# Map JetBrains console output attributes (found in <attributes>) to VS Code terminal ANSI color ids
CONSOLE_ATTR_TO_TERMINAL = {
    # Standard ANSI colors
    "CONSOLE_BLACK_OUTPUT": "terminal.ansiBlack",
    "CONSOLE_RED_OUTPUT": "terminal.ansiRed",
    "CONSOLE_GREEN_OUTPUT": "terminal.ansiGreen",
    "CONSOLE_YELLOW_OUTPUT": "terminal.ansiYellow",
    "CONSOLE_BLUE_OUTPUT": "terminal.ansiBlue",
    "CONSOLE_MAGENTA_OUTPUT": "terminal.ansiMagenta",
    "CONSOLE_CYAN_OUTPUT": "terminal.ansiCyan",
    "CONSOLE_WHITE_OUTPUT": "terminal.ansiWhite",
    # Bright variants
    "CONSOLE_RED_BRIGHT_OUTPUT": "terminal.ansiBrightRed",
    "CONSOLE_GREEN_BRIGHT_OUTPUT": "terminal.ansiBrightGreen",
    "CONSOLE_YELLOW_BRIGHT_OUTPUT": "terminal.ansiBrightYellow",
    "CONSOLE_BLUE_BRIGHT_OUTPUT": "terminal.ansiBrightBlue",
    "CONSOLE_MAGENTA_BRIGHT_OUTPUT": "terminal.ansiBrightMagenta",
    "CONSOLE_CYAN_BRIGHT_OUTPUT": "terminal.ansiBrightCyan",
    # JetBrains uses DARKGRAY to represent bright black
    "CONSOLE_DARKGRAY_OUTPUT": "terminal.ansiBrightBlack",
    # Additional convenience mappings
    # Normal console text color
    "CONSOLE_NORMAL_OUTPUT": "terminal.foreground",
    # Errors often red in terminals; map as a best-effort
    "CONSOLE_ERROR_OUTPUT": "terminal.ansiRed",
}

def font_type_to_vscode(font_type: int) -> str:
    """Map JetBrains FONT_TYPE bit flags to VS Code fontStyle string."""
    if not font_type:
        return ""
    parts = []
    if font_type & 1:  # bold
        parts.append("bold")
    if font_type & 2:  # italic
        parts.append("italic")
    # JetBrains may encode underline via EFFECT_TYPE=1, handled elsewhere
    return " ".join(parts)


def _resolve_scope_through_parents(attr) -> str | None:
    """Given a colorSchemeTool.Attribute, walk parent chain to find a scope string."""
    seen = set()
    cur = attr
    while cur is not None and cur not in seen:
        seen.add(cur)
        scope = getattr(cur, 'scope', None)
        if scope:
            return scope
        cur = getattr(cur, 'parent', None)
    return None


def dynamic_mapping_from_repo() -> dict:
    """Build mapping by scanning colorSchemeTool's declared Attributes and inheriting scopes."""
    try:
        from colorSchemeTool import all_attributes  # populated at import time
    except Exception:
        return {}

    mapping: dict[str, str] = {}
    for attr in list(all_attributes):
        jb_name = getattr(attr, 'id', None)
        if not jb_name:
            continue
        scope = _resolve_scope_through_parents(attr)
        if scope:
            mapping[jb_name] = scope
    return mapping


def get_scope_for_jb_name(jb_name: str) -> str | None:
    """Resolve a JetBrains attribute id to a VS Code TextMate scope using dynamic mapping with static fallbacks."""
    dyn = dynamic_mapping_from_repo()
    if jb_name in dyn:
        return dyn[jb_name]
    return JB_TO_VSCODE_SCOPE.get(jb_name)
