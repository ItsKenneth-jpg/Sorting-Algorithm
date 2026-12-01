full_name = "Kenneth Baron Cañon"

# Exclude any name part containing symbols (e.g., "B." is excluded because of '.')
valid_names = [part for part in full_name.split() if part.isalpha()]

# Build unsorted array while discarding duplicate letters (case-insensitive)
unsorted_letters = []
seen = set()

for name in valid_names:
    for ch in name:
        lower_ch = ch.lower()
        if lower_ch not in seen:
            seen.add(lower_ch)
            unsorted_letters.append(ch)

# Copy unsorted array before sorting
sorted_letters = unsorted_letters.copy()

# Bubble Sort (case-insensitive alphabetical order)
n = len(sorted_letters)
for i in range(n):
    for j in range(0, n - i - 1):
        if sorted_letters[j].lower() > sorted_letters[j + 1].lower():
            sorted_letters[j], sorted_letters[j + 1] = sorted_letters[j + 1], sorted_letters[j]

print("Unsorted array:", unsorted_letters)
print("Sorted array:  ", sorted_letters)