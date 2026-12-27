#!/bin/sh
# Run the project's private Sage environment without changing the login shell.
set -eu
export MAMBA_ROOT_PREFIX="${BOUSSINESQ_MAMBA_ROOT:-$HOME/.local/share/boussinesq-mamba}"
case "${1-}" in
    *.py) exec micromamba run -n sage python "$@" ;;
    *) exec micromamba run -n sage sage "$@" ;;
esac
