#!/usr/bin/env python3
"""Review 127, part one: every closed surface through every face, counted with no symmetry reduction.

Block a fine lattice of sides (TB, 4B, 4B, 4B) by straight paths of B links, T = 2 or 4.  The links ON the
coarse paths are fixed; all others are free.  A connected set of faces, joined through free links, is
CLOSED when each of its free links is used at least twice.  Only closed sets have nonzero activity.

  Lemma G1.  Through size nine, the closed sets containing any given face number at most
             B = 2:  1 of size 4, 4 of size 6, 20 of size 8, 24 of size 9;
             B = 3:  4 of size 6, 1 of size 9;
             and there are none of any other size.  The counts are the same at T = 2 and T = 4.
  Lemma G2.  Every closed set of size B^2 is the flat disk spanning one coarse plaquette.

Method.  Include-or-forbid branching: at a free link used once, one of the other faces on it must be
present; at a closed set, some neighbour must be.  Each branch forbids the faces tried before it, so every
set is produced exactly once and no duplicate removal is needed.  EVERY face of a fundamental cell is
used as a root - 96 at B = 2 and 486 at B = 3 - so no symmetry argument enters.

Integers only: no floating point, no division except exact floor division, no square roots, no solver."""

LIMIT = 9
PLANES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
MAXIMA = {2: ((4, 1), (6, 4), (8, 20), (9, 24)), 3: ((6, 4), (9, 1))}
TOTALS = {2: ((4, 24), (6, 384), (8, 768), (9, 864)), 3: ((6, 1944), (9, 54))}


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def build(b, t):
    """faces with their free links, and for each free link the faces on it."""
    size = (b*t, 4*b, 4*b, 4*b)
    stride = (size[1]*size[2]*size[3], size[2]*size[3], size[3], 1)
    volume = size[0]*stride[0]
    sides, around, place = [], [[] for _ in range(4*volume)], []
    for s in range(volume):
        v = tuple(s//stride[i] % size[i] for i in range(4))
        place.append(v)
        for i, j in PLANES:
            out = []
            for k, along in ((i, None), (j, None), (j, i), (i, j)):
                u = tuple((v[l] + (l == along)) % size[l] for l in range(4))
                if any(u[l] % b for l in range(4) if l != k):
                    out.append(4*sum(u[l]*stride[l] for l in range(4)) + k)
            face = len(sides)
            sides.append(tuple(out))
            for l in out:
                around[l].append(face)
    need(all(2 <= len(x) <= 4 for x in sides), "a face has fewer than two free links")
    need(set(len(x) for x in around) == {0, 6}, "a free link is not on exactly six faces")
    need(sum(1 for x in around if not x)*b*b*b == 4*volume, "the fixed links are not the coarse paths")
    return place, sides, around


def closed_sets(root, sides, around, limit):
    state, used, chosen, found = {root: 1}, {}, [root], []
    for l in sides[root]:
        used[l] = 1

    def walk(single):
        m = len(chosen)
        if single > 4*(limit-m):
            return
        if single:
            best = None
            for f in chosen:
                for l in sides[f]:
                    if used[l] == 1:
                        options = [g for g in around[l] if g not in state]
                        if best is None or len(options) < len(best):
                            best = options
        else:
            found.append(tuple(chosen))
            if m == limit:
                return
            best = sorted({g for f in chosen for l in sides[f] for g in around[l] if g not in state})
        for g in best:
            left = single
            for l in sides[g]:
                c = used.get(l, 0)
                left += (c == 0) - (c == 1)
                used[l] = c+1
            state[g] = 1
            chosen.append(g)
            walk(left)
            chosen.pop()
            for l in sides[g]:
                used[l] -= 1
            state[g] = 2
        for g in best:
            del state[g]
    walk(len(sides[root]))
    return found


def is_disk(faces, place, b):
    """all in one plane, on the coarse lattice across it, inside one coarse cell along it."""
    plane = faces[0] % 6
    key = set()
    for f in faces:
        v = place[f//6]
        if f % 6 != plane or any(v[l] % b for l in range(4) if l not in PLANES[plane]):
            return False
        key.add(tuple(v[l]//b if l in PLANES[plane] else v[l] for l in range(4)))
    return len(key) == 1 and len(faces) == b*b


def survey(b, t, limit):
    place, sides, around = build(b, t)
    most, total, roots = {}, {}, 0
    for s in range(len(place)):
        if max(place[s]) >= b:
            continue
        for p in range(6):
            roots += 1
            count = {}
            for faces in closed_sets(6*s+p, sides, around, limit):
                need(len(set(faces)) == len(faces), "a face was used twice")
                if len(faces) == b*b:
                    need(is_disk(faces, place, b), "a closed set of the disk area is not the disk")
                count[len(faces)] = count.get(len(faces), 0) + 1
            need(count.get(b*b, 0) <= 1, "two disks pass through one face")
            for m, c in count.items():
                most[m] = max(most.get(m, 0), c)
                total[m] = total.get(m, 0) + c
    need(roots == 6*b*b*b*b, "not every face of the cell was a root")
    need(all(c % m == 0 for m, c in total.items()), "a set was not seen once from each of its faces")
    return roots, tuple(sorted(most.items())), tuple(sorted(total.items()))


def rejects(claim):
    try:
        claim()
    except ArithmeticError:
        return True
    return False


def run():
    out, seen = [], {}
    for b in (2, 3):
        for t in (2, 4):
            roots, most, total = survey(b, t, LIMIT)
            need(most == MAXIMA[b], "the per-face maxima moved")
            need(total == TOTALS[b], "the totals moved")
            seen[b, t] = most
            out.append("R127_G1 box=B%d_T%d|evidence=ENUMERATED_COMPLETELY|roots=%d|symmetry_used=NONE"
                       "|limit=%d|most_through_one_face=%s|sets_per_cell=%s|other_sizes=NONE|json=0"
                       % (b, t, roots, LIMIT, ",".join("size%d:%d" % x for x in most),
                          ",".join("size%d:%d" % (m, c//m) for m, c in total)))
    need(all(seen[b, 2] == seen[b, 4] for b in (2, 3)), "the two time lengths disagree")
    out.append("R127_G2 statement=EVERY_CLOSED_SET_OF_AREA_B_SQUARED_IS_THE_FLAT_DISK"
               "|evidence=ENUMERATED_COMPLETELY|boxes=4|smallest_other_closed_set=6_FACES"
               "|same_at_T2_and_T4=YES|json=0")
    place, sides, around = build(2, 2)
    root = next(6*s+p for s in range(len(place)) for p in range(6)
                if max(place[s]) < 2 and any(len(x) == 4 for x in closed_sets(6*s+p, sides, around, 4)))
    claims = (
        lambda: need(not closed_sets(root, sides, around, 4), "a face of a disk lies in a closed set"),
        lambda: need(all(len(x) == 4 for x in closed_sets(root, sides, around, 6)),
                     "there is a closed set besides the disk"),
        lambda: need(is_disk(next(x for x in closed_sets(root, sides, around, 6) if len(x) == 6), place, 2),
                     "a six-face closed set is not a disk"))
    names = ("NO_CLOSED_SET_AT_A_DISK_FACE", "THE_DISK_IS_THE_ONLY_CLOSED_SET", "SIX_FACES_FORM_A_DISK")
    rejected = sum(1 for c in claims if rejects(c))
    need(rejected == len(claims), "a control did not bite")
    out.append("R127_G_CONTROLS rejected=%d/%d|names=%s|json=0" % (rejected, len(claims), ",".join(names)))
    return out


if __name__ == "__main__":
    for line in run():
        print(line)
