#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
replay_program() {
    program=$1
    receipt=$2
    shift 2
    python3 -B "$program" "$@" > "$scratch/result"
    cmp "$receipt" "$scratch/result"
    python3 -OB "$program" "$@" > "$scratch/result-opt"
    cmp "$receipt" "$scratch/result-opt"
    printf 'PASS  %s  normal and optimized\n' "$receipt"
}
replay_program transfer75.py transfer75.hbp
replay_program periodic75.py periodic75.hbp
replay_program periodic75.py periodic75-weights.hbp --weights
replay_program physical75.py physical75.hbp
replay_program join75.py join75.hbp
reject_program() {
    if python3 -OB "$scratch/$1" >"$scratch/out" 2>"$scratch/error"; then
        echo "Control unexpectedly accepted"
        exit 1
    fi
    grep -F "$2" "$scratch/error" >/dev/null
    printf 'REJECT  %s\n' "$2"
}
sed 's/14,2,8,3,9,22/14,14,8,3,9,22/' transfer75.py > "$scratch/repeat.py"
reject_program repeat.py 'fresh integration link'
sed 's/(1,-1,0,0)/(1,1,0,0)/' transfer75.py > "$scratch/longitudinal.py"
reject_program longitudinal.py horizontal
sed 's/1000\*top<9\*bot/1000*top<8*bot/' periodic75.py > "$scratch/too-small.py"
reject_program too-small.py 'disk upper'
cp physical75.py "$scratch/physical75.py"
awk -F"|" 'BEGIN {OFS="|"} $1=="WEIGHT" && !changed {$NF=1;changed=1} {print}' periodic75-weights.hbp > "$scratch/periodic75-weights.hbp"
reject_program physical75.py 'physical row threshold'
printf 'PASS  5 output pairs and 4 negative controls\n'
