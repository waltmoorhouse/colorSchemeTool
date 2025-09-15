[![JetBrains team project](http://jb.gg/badges/team.svg)](https://confluence.jetbrains.com/display/ALL/JetBrains+on+GitHub)
# colorSchemeTool for JetBrains IDEs
This tool can help you convert color schemes used in TextMate and VS Code and make them compatible with IntelliJ-based IDEs, such as IntelliJ IDEA, WebStorm, and PyCharm.

Please note that converted color schemes may not look 100% precise because of the differences between the tools. If you spot any significant issues or encounter a problem, please report them [here](https://github.com/JetBrains/colorSchemeTool/issues).

Note that the tool requires Python version 2.7. The default version of Python installed on macOS X Snow Leopard is 2.6; you'll need to use Python from MacPorts/Homebrew if you'd like to run the tool on 10.6.

# How to convert VSCode theme
**Note:** please check if the desired theme already exists in the [JetBrains plugin repository](https://plugins.jetbrains.com/) before converting it.
1. Clone the `colorSchemeTool` code.
2. Download the JSON file with the VS Code theme you’d like to convert.
3. Move the JSON file to the `vscThemes` folder under `colorSchemeTool`.
4. Run the `convert.sh` script.
5. Check the `intellijThemes` folder – you should find a new `.icls` file there.


## How to apply converted theme
1. In your IDE, go to `Preferences / Settings | Editor | Color Scheme`.
2. Click on the `Show Scheme Actions` gear icon and select `Import Scheme...`.
3. Choose the newly converted `.icls` file.

# Below fuctionality added by GitHub Copilot AI using GPT-5, use at your own risk!

## Convert JetBrains .icls to VS Code JSON
You can now convert a JetBrains color scheme directly to a VS Code theme JSON without using TextMate as an intermediate step.

- Default output file name (next to input):
	./icls2vscode.sh examples/Colorful_Darcula_Theme.icls

- Custom output file name:
	./icls2vscode.sh -o ./vscThemes/Colorful_Darcula_Theme.json examples/Colorful_Darcula_Theme.icls

The output JSON follows VS Code’s color theme schema with top-level "colors" and "tokenColors" entries.

### Merge onto an existing VS Code theme
If your exported `.icls` only contains a subset of colors (common for JetBrains exports), you can overlay those onto a full VS Code theme as a base. This produces a complete theme while applying your ICLS changes.

- Merge onto base:
	./icls2vscode.sh --base examples/known/vscode_Darcula.json examples/Colorful_Darcula_Theme.icls

- With custom output filename:
	./icls2vscode.sh --base examples/known/vscode_Darcula.json -o ./vscThemes/Colorful_Darcula_Theme.json examples/Colorful_Darcula_Theme.icls

Notes:
- Base theme keys are preserved. ICLS-derived "colors" overwrite base colors with the same keys. ICLS-derived tokenColors are appended at the end so they take precedence when scopes overlap.
- The resulting theme name is set from the ICLS filename. Base metadata such as "type" remains intact.

### Console/terminal colors
When your ICLS includes console color attributes, they’re mapped to VS Code terminal ANSI colors:
- CONSOLE_*_OUTPUT → terminal.ansi* (and CONSOLE_NORMAL_OUTPUT → terminal.foreground)
- CONSOLE_BACKGROUND_KEY already maps to editor.background and terminal.background.

### Package to a VS Code extension (.vsix)
You can package the generated theme into a simple VS Code extension ZIP for easy install:

- Merge and package in one step:
	./icls2vscode.sh --base examples/known/vscode_Darcula.json --vsix examples/Colorful_Darcula_Theme.icls

This creates dist/Colorful_Darcula_Theme.vsix with a minimal extension (package.json + themes/<theme>.json).

- Include README and icon (optional):
	./icls2vscode.sh --base examples/known/vscode_Darcula.json --vsix \
	  --readme ./README.md --icon ./images/theme-icon.png \
	  examples/Colorful_Darcula_Theme.icls

The README will be copied to the extension root as README.md; the icon will be placed under extension/images/ and referenced by the package.json’s "icon" field.

- Set publisher and version (optional; defaults are publisher=local, version=0.0.1):
	./icls2vscode.sh --base examples/known/vscode_Darcula.json --vsix \
	  --publisher mycompany --version 1.2.3 \
	  examples/Colorful_Darcula_Theme.icls

These values populate package.json's "publisher" and "version" fields in the generated VSIX.
