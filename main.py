"""Write the entry text: a Node.js 22 JSON cleanup program.

The program reads a JSON array of objects from stdin, keeps the first
record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
"""
import os

ENTRY = '''// Keep the first record for each id, then sort by numeric id.
const fs = require("node:fs");

// Empty or whitespace-only stdin means no records, not an error.
// A leading byte-order mark is stripped: JSON.parse rejects it.
const input = fs.readFileSync(0, "utf8").replace(/^\\uFEFF/, "");
const records = input.trim() === "" ? [] : JSON.parse(input);

const firstById = new Map();
for (const record of records) {
  // Later duplicates are dropped, whatever data they carry.
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids as numbers (negatives and large safe integers
// included), never as strings. Records pass through untouched,
// so every field is preserved.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

process.stdout.write(JSON.stringify(cleaned));
'''


def main():
    # Fail loudly here rather than emit a text the gate would reject:
    # the entry must be 1-1000 characters and not only whitespace.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry text is {len(ENTRY)} chars, outside 1-1000")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    # newline="" keeps the written bytes exactly ENTRY on every platform.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
