import json
line_number = 1
valid_objects = []
corrupted_lines = []

with open("telemetry", "r", encoding="utf-8") as f:
    for line in f:
        clean_line = line.strip()
        parts = clean_line.split("|")
        if len(parts) != 4:
            corrupted_lines.append({
                "line": line_number,
                "reason": "missing data",
                "raw_data": clean_line
            })
        else:
            name = parts[0].strip()
            obj_type = parts[1].strip()
            try:
                distance = float(parts[2].strip())
                magnitude = float(parts[3].strip())
                if distance <= 0:
                    corrupted_lines.append({
                        "line": line_number,
                        "reason": "negative distance",
                        "raw_data": clean_line
                    })
                else:
                    valid_objects.append({
                        "name": name,
                        "type": obj_type,
                        "distance": distance,
                        "magnitude": magnitude
                    })
            except ValueError:
                corrupted_lines.append({
                    "line": line_number,
                    "reason": "invalid number",
                    "raw_data": clean_line
                })
        line_number += 1

with open("rescued_catalog.json", "w", encoding="utf-8") as f:
    json.dump(valid_objects, f, indent=4, ensure_ascii=False)
with open("corrupted_report.json", "w", encoding="utf-8") as f:
    json.dump(corrupted_lines, f, indent=4, ensure_ascii=False)

print(f"Valid objects: {len(valid_objects)}")
print(f"Corrupted lines: {len(corrupted_lines)}")
print("Done! JSON files created.")