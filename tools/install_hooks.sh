#!/usr/bin/env bash
# Installs a pre-commit hook that blocks sale-grade model files from being committed.
set -e
root="$(git rev-parse --show-toplevel)"
cat > "$root/.git/hooks/pre-commit" <<'EOF'
#!/usr/bin/env bash
python3 tools/check_repo_rights.py --staged
EOF
chmod +x "$root/.git/hooks/pre-commit"
echo "pre-commit rights check installed"
