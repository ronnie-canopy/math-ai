#!/bin/zsh
# Run by double-clicking this file in Finder. Sign-in stays in WolframScript.
set -eu
cd "${0:A:h}/../.."
export PATH="/opt/homebrew/bin:$PATH"
kernel="/Applications/Wolfram Engine.app/Contents/MacOS/WolframKernel"
activated=0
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
            # The kernel accepts a key directly, without the cloud sign-in.
            echo "Wolfram Cloud is unavailable (HTTP $http_code), so signing in will not work now."
            echo "An activation key from your Wolfram Account (https://account.wolfram.com/) may still work."
            printf "Paste the key here, or press Return to stop: "
            read -rs key; echo
            [[ -n "$key" ]] || exit 1
            "$kernel" -activate "$key"
            wolframscript -local -code '$Version'
            activated=1
            ;;
    esac
    if (( ! activated )); then
        print -r -- "$local_version" >&2
        echo "Opening Wolfram's activation prompt. Sign in here only."
    fi
    if (( ! activated )) && ! { wolframscript -activate && wolframscript -local -code '$Version' }; then
        echo "Local activation is still incomplete. Check the keys in your Wolfram Account."
        echo "For help with a free license, see https://www.wolfram.com/engine/faq/."
        exit 1
    fi
fi
output=$(mktemp -d "${TMPDIR:-/tmp}/wolfram-bench.XXXXXXXX")
.venv.nosync/bin/python research-kit/tools/wolfram_bench.py --json "$output/times.json"
echo "Timings and checks saved to $output/times.json"
