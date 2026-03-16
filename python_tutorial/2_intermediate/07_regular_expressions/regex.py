import re

text = "The rain in Spain falls mainly in the plain."

# Search (finds the first occurrence)
match = re.search("^The.*plain.$", text)
if match:
    print("MATCH FOUND!")

# Findall
words_with_ain = re.findall(r"\b\w*ain\b", text)
print(f"Words ending in 'ain': {words_with_ain}")

# Split
parts = re.split("\s", text)
print(f"Split by whitespace: {parts}")

# Sub (Replace)
new_text = re.sub("Spain", "Portugal", text)
print(f"Replaced text: {new_text}")
