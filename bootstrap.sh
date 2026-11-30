#!/usr/bin/env bash
set -euo pipefail

for tool in git uv prek; do
    if ! command -v "$tool" >/dev/null; then
        case "$tool" in
            git) hint='See https://git-scm.com/downloads' ;;
            uv) hint='Install uv 0.13 or newer: https://docs.astral.sh/uv/getting-started/installation/' ;;
            prek) hint='With Homebrew: brew install prek. Other options: https://prek.j178.dev/installation/' ;;
        esac
        printf 'Missing %s. %s\nThen rerun ./bootstrap.sh.\n' "$tool" "$hint" >&2
        exit 1
    fi
done

if ! cdup=$(git rev-parse --show-cdup 2>/dev/null) || [[ -n "$cdup" || ! -f ./bootstrap.sh || ! -f uv.lock || ! -f prek.toml ]]; then
    echo 'Run ./bootstrap.sh from the root of the standalone lab clone, not the authoring workspace.' >&2
    exit 1
fi

uv sync --locked || {
    echo 'Dependency setup failed. Check network access and use uv 0.13 or newer with Python 3.14 available to uv.' >&2
    exit 1
}
prek validate-config prek.toml
prek install --prepare-hooks || {
    echo 'Hook installation failed. Check that prek is 0.5.5 or newer, GitHub is reachable, and the clone permits installing a pre-commit hook.' >&2
    exit 1
}
printf '%s\n' 'Setup complete. Run: prek run -a'
