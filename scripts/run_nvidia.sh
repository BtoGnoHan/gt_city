#!/usr/bin/env bash
# Run any command on the NVIDIA GPU using PRIME render offload.
# Usage: scripts/run_nvidia.sh python tools/gpu_check.py
set -euo pipefail

if [ "$#" -eq 0 ]; then
    echo "Usage: $0 <command> [args...]" >&2
    exit 2
fi

export __NV_PRIME_RENDER_OFFLOAD=1
export __GLX_VENDOR_LIBRARY_NAME=nvidia
exec "$@"
