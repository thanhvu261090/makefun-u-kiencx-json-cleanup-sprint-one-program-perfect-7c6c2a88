[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/thanhvu261090/makefun-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/thanhvu261090/makefun-u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

Entry for the make.fun bounty
`u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`.

`main.py` (Python 3, standard library only) writes one text,
`entry.txt`, to `$MAKEFUN_OUTPUT_DIR` (default `/output`) and prints it.
That text is the entry: a Node.js 22 standard-library-only program that

- reads a JSON array of objects from stdin,
- keeps the **first** record for each `id`, dropping later duplicates
  even when they carry different data,
- sorts the survivors by ascending **numeric** `id` (negatives and
  large safe integers included — never a string sort),
- writes exactly the resulting JSON array to stdout, every field of
  each surviving record preserved, and `[]` for an empty array.

## How the entry program works

- One pass through the records with a `Map` keyed by `id`: the first
  record seen for an id is stored, later ones are skipped. That is
  linear time, with nothing quadratic on large inputs.
- Survivors are sorted with `(a.id > b.id) - (a.id < b.id)`. Comparing
  with `>` / `<` instead of subtracting ids or comparing them as
  strings keeps negatives and large safe integers in true numeric
  order.
- Output discipline: standard library only (`node:fs`), no logging,
  and stdout is exactly the JSON array.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
# writes /tmp/out/entry.txt and prints the entry program

echo '[{"id":2,"v":"b"},{"id":-1,"v":"a"},{"id":2,"v":"dup"}]' \
  | node /tmp/out/entry.txt
# [{"id":-1,"v":"a"},{"id":2,"v":"b"}]
```

## Verification

`main.py` itself was verified with `python3 -P -s main.py` (isolated,
no site packages) with `MAKEFUN_OUTPUT_DIR` pointed at a temp
directory, and the generated `entry.txt` was checked to be within the
1–1000 character gate before being run. The entry program was then
run under Node against cases covering:
first-record-wins duplicates with different data, negative ids,
large safe integers (9007199254740991 vs 9007199254740990), the empty
array, nested fields preserved intact, and unsorted input. All cases
produced exactly the expected JSON array.
