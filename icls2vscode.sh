#!/bin/bash
set -euo pipefail

usage() {
  echo "Usage: $(basename "$0") [--base base.json] [--vsix] [--publisher name] [--version 1.2.3] [--readme README.md] [--icon icon.png] [-o output.json] input.icls"
}

OUT=""
IN=""
BASE=""
VSIX=false
README_SRC=""
ICON_SRC=""
PUBLISHER="local"
EXT_VERSION="0.0.1"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --base)
      shift
      BASE="$1"
      shift
      ;;
    --vsix)
      VSIX=true
      shift
      ;;
    --publisher)
      shift
      PUBLISHER="$1"
      shift
      ;;
    --version)
      shift
      EXT_VERSION="$1"
      shift
      ;;
    --readme)
      shift
      README_SRC="$1"
      shift
      ;;
    --icon)
      shift
      ICON_SRC="$1"
      shift
      ;;
    -o)
      shift
      OUT="$1"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      IN="$1"
      shift
      ;;
  esac
done

if [[ -z "${IN}" ]]; then
  usage
  exit 1
fi

if [[ -z "${OUT}" ]]; then
  BASENAME="${IN%.*}"
  OUT="${BASENAME}.json"
fi

DIR="$(cd "$(dirname "$0")" && pwd)"

# Prefer local venv python if present
PY_BIN="${DIR}/.venv/bin/python"
if [[ ! -x "$PY_BIN" ]]; then
  if command -v python3 >/dev/null 2>&1; then
    PY_BIN="python3"
  elif command -v python >/dev/null 2>&1; then
    PY_BIN="python"
  else
    echo "No Python interpreter found. Please install python3 or create a .venv." >&2
    exit 127
  fi
fi

CMD=("$PY_BIN" "${DIR}/icls_to_vscode.py")
if [[ -n "${BASE}" ]]; then
  CMD+=("--base" "${BASE}")
fi
CMD+=("${IN}" "${OUT}")

"${CMD[@]}"

# If packaging requested, scaffold a minimal VS Code extension with this theme and zip to .vsix
if [[ "${VSIX}" == true ]]; then
  THEME_NAME="$(basename "${OUT}")"
  THEME_ID_NOEXT="${THEME_NAME%.json}"
  PKG_DIR="${DIR}/dist/${THEME_ID_NOEXT}"
  # Start from a clean package directory to avoid stale files
  rm -rf "${PKG_DIR}"
  EXT_DIR="${PKG_DIR}/extension"
  mkdir -p "${EXT_DIR}/themes"
  cp "${OUT}" "${EXT_DIR}/themes/${THEME_NAME}"

  # Infer uiTheme (vs, vs-dark, hc-black) from the generated theme's "type" if available
  UI_TYPE="$($PY_BIN - <<'PY' "$OUT"
import json, sys
try:
    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        data = json.load(f)
    print(data.get('type', ''))
except Exception:
    print('')
PY
)"
  UI_THEME="vs-dark"
  case "${UI_TYPE}" in
    light) UI_THEME="vs" ;;
    dark) UI_THEME="vs-dark" ;;
    hc) UI_THEME="hc-black" ;;
  esac

  # Optional README
  if [[ -n "${README_SRC}" ]]; then
    if [[ -f "${README_SRC}" ]]; then
      cp "${README_SRC}" "${EXT_DIR}/README.md"
    else
      echo "Warning: README file not found: ${README_SRC}" >&2
    fi
  fi

  # Optional icon
  ICON_REL=""
  if [[ -n "${ICON_SRC}" ]]; then
    if [[ -f "${ICON_SRC}" ]]; then
      mkdir -p "${EXT_DIR}/images"
      ICON_BASE="$(basename "${ICON_SRC}")"
      cp "${ICON_SRC}" "${EXT_DIR}/images/${ICON_BASE}"
      ICON_REL="images/${ICON_BASE}"
    else
      echo "Warning: icon file not found: ${ICON_SRC}" >&2
    fi
  fi

  # Prepare optional icon JSON line
  ICON_JSON=""
  if [[ -n "${ICON_REL}" ]]; then
    ICON_JSON="  \"icon\": \"./${ICON_REL}\","
  fi

  # Create a minimal package.json if not present
  cat > "${EXT_DIR}/package.json" <<EOF
{
  "name": "${THEME_ID_NOEXT//[^a-zA-Z0-9_-]/-}",
  "displayName": "${THEME_ID_NOEXT}",
  "publisher": "${PUBLISHER}",
  "version": "${EXT_VERSION}",
  "engines": { "vscode": "^1.70.0" },
  "categories": ["Themes"],
${ICON_JSON}
  "contributes": {
    "themes": [
      {
        "label": "${THEME_ID_NOEXT}",
        "uiTheme": "${UI_THEME}",
        "path": "./themes/${THEME_NAME}"
      }
    ]
  }
}
EOF

  # Create fresh VSIX (remove existing to avoid appending old entries)
  (cd "${PKG_DIR}" && rm -f "../${THEME_ID_NOEXT}.vsix" && zip -X -q -r "../${THEME_ID_NOEXT}.vsix" extension)
  echo "Packaged VSIX: dist/${THEME_ID_NOEXT}.vsix"
fi
