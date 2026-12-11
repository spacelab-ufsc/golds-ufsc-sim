#!/usr/bin/env bash
set -eu

group_dir=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
gmat=/home/gabriel/gmat-rhel7-x64-R2026a/GMAT/R2026a/bin/GmatConsole

if [[ ! -x "$gmat" ]]; then
    printf 'GMAT executable unavailable: %s\n' "$gmat" >&2
    exit 1
fi

status=0
for id in A{01..06}; do
    script="$group_dir/$id/${id,,}.script"
    log="$group_dir/$id/${id,,}.log"
    printf 'Running %s...\n' "$id"
    start_ms=$(date +%s%3N)
    if "$gmat" --run "$script" > "$log" 2>&1 && grep -Fq 'Mission run completed.' "$log"; then
        printf '%s completed.\n' "$id"
    else
        printf '%s failed. See %s\n' "$id" "$log" >&2
        status=1
    fi
    elapsed_ms=$(( $(date +%s%3N) - start_ms ))
    printf '%s elapsed time: %d.%03d s\n' "$id" "$((elapsed_ms / 1000))" "$((elapsed_ms % 1000))"
done

exit "$status"
