#!/bin/bash

# Read the input JSON file, extract required fields, sort by name, and write to output
python3 << 'EOF'
import json
import sys

# Read input file
with open('/app/input.json', 'r') as f:
    data = json.load(f)

# Transform: extract required fields and sort by name
transformed = []
for user in data:
    transformed_user = {
        "id": user.get("id"),
        "name": user.get("name"),
        "email": user.get("email"),
        "age": user.get("age")
    }
    transformed.append(transformed_user)

# Sort by name
transformed.sort(key=lambda x: x["name"])

# Write output file
with open('/app/output.json', 'w') as f:
    json.dump(transformed, f, indent=2)

print("JSON transformation completed successfully")
EOF
