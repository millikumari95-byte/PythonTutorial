# Creating a dictionary (Key-Value pairs)
user = {
    "name": "Alice",
    "age": 25,
    "job": "Dev"
}

# Accessing values
print(f"Name: {user['name']}")
print(f"Job: {user.get('job')}")

# Modifying and adding
user["age"] = 26
user["email"] = "alice@mail.com"

# Iterating
print("Dictionary Keys:", user.keys())
print("Dictionary Values:", user.values())

for key, value in user.items():
    print(f"{key}: {value}")
