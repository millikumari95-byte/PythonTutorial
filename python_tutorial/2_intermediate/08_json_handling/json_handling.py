import json

# Python Dictionary
data = {
    "name": "Alice",
    "age": 30,
    "is_student": False,
    "courses": ["Math", "Sci"]
}

# Serialize (Dict to JSON String)
json_str = json.dumps(data, indent=4)
print("JSON String:")
print(json_str)

# Deserialize (JSON String to Dict)
new_data = json.loads(json_str)
print(f"Deserialized Dictionary Name: {new_data['name']}")

# Working with files
with open("data.json", "w") as f:
    json.dump(data, f)

with open("data.json", "r") as f:
    loaded_data = json.load(f)
    print(f"Loaded from file: {loaded_data}")
