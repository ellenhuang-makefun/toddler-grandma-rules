import os
parts = []
parts.append("Grandma said ")
parts.append("no broccoli. ")
parts.append("And Grandma is ")
parts.append("YOUR mama, ")
parts.append("so you have ")
parts.append("to listen.")
entry = "".join(parts)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
