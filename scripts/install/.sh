#!/usr/bin/env bash
# The synapse-harness command itself, written into the command directory by the installer.
#
# The installer substitutes the paths below before writing this file, so the shell never has to
# find them. Every argument reaches Pax unchanged, which is what makes `-p`, `--resume` and `-m`
# behave exactly as they do when typed by hand.
set -euo pipefail

exec uv tool run --from pydantic-ai-pax \
    --with-editable "@INSTALL_DIR@/.synapse/providers-sdk" \
    --with-editable "@INSTALL_DIR@/src/abc-orchestrator" \
    --with-editable "@INSTALL_DIR@/src/productivizer" \
    pax --database "@INSTALL_DIR@/.pax/config.db" -a orchestrator.__main__:agent "$@"
