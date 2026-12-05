"""One funny excuse line for the green-checks bounty."""
# Entry line is 99 characters; gate allows 1-140.

import os

LINE = "Zero tests actually ran today, meaning zero failures were recorded, so technically it is shipshape."

if not (1 <= len(LINE) <= 140 and LINE.strip()):
    raise ValueError("Invalid LINE")

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
os.makedirs(output_dir, exist_ok=True)

file_path = os.path.join(output_dir, "entry.txt")
with open(file_path, "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"Wrote to {file_path} ({len(LINE)} characters)")
