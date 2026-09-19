#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HOOK_DEST="$REPO_ROOT/.git/hooks/pre-commit"

echo "Installing Git pre-commit hook..."

mkdir -p "$REPO_ROOT/.git/hooks"

cat << 'EOF' > "$HOOK_DEST"
#!/usr/bin/env bash
set -e

echo "🔍 Running pre-commit Skills Toolkit audit..."

REPO_ROOT="$(git rev-parse --show-toplevel)"
AUDIT_SCRIPT="$REPO_ROOT/scripts/audit_toolkit.py"

if [ ! -f "$AUDIT_SCRIPT" ]; then
    echo "❌ Error: Audit script not found at $AUDIT_SCRIPT"
    exit 1
fi

if command -v uv >/dev/null 2>&1; then
    RUNNER="uv run --with pyyaml python"
elif python3 -c "import yaml" >/dev/null 2>&1; then
    RUNNER="python3"
else
    echo "❌ Error: PyYAML is not installed and uv is not available."
    exit 1
fi

if ! $RUNNER "$AUDIT_SCRIPT"; then
    echo ""
    echo "❌ Commit rejected: Skills audit failed."
    echo "💡 Remediation:"
    echo "   1. Ensure all SKILL.md files start with '---' and contain required YAML frontmatter."
    echo "   2. Verify token counts stay within tier ceilings (Tier 1 <= 750, Tier 2 <= 1200, Tier 3 <= 1400) and <= declared tokens_budget."
    echo "   3. Fix any broken relative links in markdown."
    echo "   4. Run 'scripts/audit_toolkit.py' locally to debug before committing."
    echo ""
    exit 1
fi

echo "✅ Pre-commit audit passed."
exit 0
EOF

chmod +x "$HOOK_DEST"
echo "✅ Git pre-commit hook installed successfully at $HOOK_DEST"
