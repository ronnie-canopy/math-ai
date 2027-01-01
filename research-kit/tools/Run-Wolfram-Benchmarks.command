#!/bin/zsh
# Run by double-clicking this file in Finder. Sign-in stays in WolframScript.
set -eu
cd "${0:A:h}/../.."
export PATH="/opt/homebrew/bin:$PATH"
if ! command -v wolframscript >/dev/null; then
    echo "WolframScript was not found. Check the local Wolfram Engine installation."
    exit 1
fi
if local_version=$(wolframscript -local -code '$Version' 2>&1); then
    print -r -- "$local_version"
else
    # Activation uses the cloud. Keep local evaluation independent of its availability.
    http_code=$(curl -q -sS --max-time 10 -o /dev/null -w '%{http_code}' https://www.wolframcloud.com/) || http_code=000
    case "$http_code" in
        000)
            echo "Could not reach Wolfram Cloud. Check the network before trying to sign in."
            exit 1
            ;;
        5??)
            echo "Wolfram Cloud is unavailable (HTTP $http_code). Skipping sign-in."
            echo "Check https://www.wolframcloud.com/ and reopen this launcher once service returns."
            exit 1
            ;;
    esac
    print -r -- "$local_version" >&2
    echo "Opening Wolfram's activation prompt. Sign in here only."
    if ! wolframscript -activate || ! wolframscript -local -code '$Version'; then
        echo "Local activation is still incomplete. Check the keys in your Wolfram Account."
        echo "For help with a free license, see https://www.wolfram.com/engine/faq/."
        exit 1
    fi
fi
output=$(mktemp -d "${TMPDIR:-/tmp}/wolfram-bench.XXXXXXXX")
.venv.nosync/bin/python research-kit/tools/wolfram_bench.py --json "$output/times.json"
echo "Timings and checks saved to $output/times.json"
