#!/usr/bin/env python3
"""Write the JSON Cleanup Sprint entry (a Node.js 22 program) to entry.txt.

The entry program reads a JSON array of objects from stdin, keeps the
first record for each id, sorts the survivors by ascending numeric id,
and writes the resulting JSON array to stdout with every field preserved.
"""

import os

ENTRY = """'use strict';
const fs = require('node:fs');

// Input is always a valid JSON array; read it whole.
const records = JSON.parse(fs.readFileSync(0, 'utf8'));

// One pass, first record per id wins; later duplicates drop.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric sort. Comparing with > and < (instead of subtracting ids or
// comparing them as strings) keeps negatives and large safe integers
// in true numeric order.
const survivors = [...firstById.values()].sort(
  (a, b) => (a.id > b.id) - (a.id < b.id)
);

process.stdout.write(JSON.stringify(survivors));
"""


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the documented
    # default when it does not.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
