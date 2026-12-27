#!/bin/sh
# Run the shared private Sage environment without changing the login shell.
# The environment keeps its original name, boussinesq-mamba.
set -eu
export MAMBA_ROOT_PREFIX="${RESEARCH_MAMBA_ROOT:-$HOME/.local/share/boussinesq-mamba}"
case "${1-}" in
    *.py) exec micromamba run -n sage python "$@" ;;
    *) exec micromamba run -n sage sage "$@" ;;
esac
