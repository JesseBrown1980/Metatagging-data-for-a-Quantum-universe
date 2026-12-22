#!/bin/sh
# Run from the extracted directory with Python 3.10 or later.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
verify() {
    program=$1
    receipt=$2
    shift 2
    python3 -B "$program" "$@" > "$work/ordinary"
    cmp "$receipt" "$work/ordinary"
    python3 -B -O "$program" "$@" > "$work/optimized"
    cmp "$receipt" "$work/optimized"
    printf 'MATCH ordinary and optimized  %s\n' "$receipt"
}
verify pr22.py pr22.hbp
verify pr22.py pr22--weights.hbp --weights
verify ym4_range71.py ym4_range71.hbp
verify ym4_range71.py ym4_range71--weights.hbp --weights
verify ym4_bridge72.py YM4-bridge72.hbp
verify ym4_bridge72.py YM4-bridge72-weights.hbp --weights
verify compare72.py YM4-compare72.hbp
verify spacetime72.py YM4-times72.hbp
verify verify_page6.py YM4-page6.hbp
verify ym4_range72_corrected.py YM4-range72-corrected.hbp
verify ym4_range72_corrected.py YM4-range72-corrected-weights.hbp --weights
python3 -B - <<'PY'
from pathlib import Path
before = Path('ym4_range71.py').read_bytes()
old = b'125*sq(t)*R(1,384)'
new = b'150*sq(t)*R(1,384)'
if before.count(old) != 1 or before.replace(old, new) != Path('ym4_range72_corrected.py').read_bytes():
    raise ValueError('expected only the coefficient to change')
for first, second in (('ym4_range71.hbp','YM4-range72-corrected.hbp'),
                      ('ym4_range71--weights.hbp','YM4-range72-corrected-weights.hbp')):
    receipt = Path(first).read_bytes()
    for a,b in ((4524,4672),(4754,4918),(4888,5062),(4947,5124)):
        old = b'|delta_var_ceil=%d|' % a
        if receipt.count(old) != 1:
            raise ValueError('original variance entry')
        receipt = receipt.replace(old, b'|delta_var_ceil=%d|' % b)
    if receipt != Path(second).read_bytes():
        raise ValueError('unexpected difference in '+second)
print('PASS  11 receipt pairs, only variance ceilings changed')
PY
