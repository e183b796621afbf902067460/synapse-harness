#!/usr/bin/env bash
# The synapse-harness command itself, written into the command directory by the installer.
#
# The installer substitutes the paths below before writing this file, so the shell never has to
# find them. `--no-project` keeps a `pyproject.toml` in the directory you start from out of the
# environment, so the orchestrator always runs on the packages installed here.
set -euo pipefail

exec uv run --no-project \
    --with "pydantic-ai-pax" \
    --with-editable "@INSTALL_DIR@/.synapse/providers-sdk" \
    --with-editable "@INSTALL_DIR@/src/abc-orchestrator" \
    --with-editable "@INSTALL_DIR@/src/productivizer" \
    python -m orchestrator "$@"
