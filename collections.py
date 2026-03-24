# Module 4 — Collections (lists, dicts, tuples, sets)
# Theme: Managing the library catalog

# ─────────────────────────────────────────────
# PART A: Lists
# ─────────────────────────────────────────────
# Ordered, changeable, allows duplicates.
# Use when sequence and order matter.

catalog = ["The Hobbit", "Dune", "Kindred"]

# Access by index (starts at 0)
print(catalog[0])     # The Hobbit
print(catalog[-1])    # Kindred (last item)

# Modify
catalog.append("Educated")         # add to end
catalog.insert(1, "Braiding Sweetgrass")  # insert at position
catalog.remove("Dune")              # remove by value
popped = catalog.pop()              # remove & return last item

print(catalog)
print(f"Removed: {popped}")
print(f"Length: {len(catalog)}")

# Slicing — grab a portion of a list
first_two = catalog[:2]
print(first_two)

# Check membership
print("Kindred" in catalog)    # True
print("Dune" in catalog)       # False (we removed it)

# Sort
catalog.sort()
print(catalog)


# ─────────────────────────────────────────────
# PART B: Dictionaries
# ─────────────────────────────────────────────
# Key-value pairs. Fast lookup by key.
# Use when you want to label your data.

book = {
    "title": "Dune",
    "author": "Frank Herbert",
    "year": 1965,
    "genre": "Science Fiction",
    "available": True
}

# Access values
print(book["title"])
print(book.get("rating", "No rating"))  # .get() won't crash if key missing

# Add / update
book["rating"] = 4.9
book["available"] = False
print(book)

# Remove a key
del book["rating"]

# Loop through a dictionary
for key, value in book.items():
    print(f"  {key}: {value}")

# Useful methods
print(book.keys())
print(book.values())


# ─────────────────────────────────────────────
# PART C: Tuples
# ─────────────────────────────────────────────
# Ordered, IMMUTABLE (cannot be changed). Lightweight.
# Use for data that should not change, like coordinates or fixed records.

location = ("Springfield", "Missouri", "65801")
print(location[0])      # Springfield
# location[0] = "Joplin"  ← This would crash — tuples are read-only

# Tuple unpacking
city, state, zip_code = location
print(f"{city}, {state} {zip_code}")


# ─────────────────────────────────────────────
# PART D: Sets
# ─────────────────────────────────────────────
# Unordered, no duplicates.
# Great for membership tests and removing duplicates.

genres_in_catalog = {"Fantasy", "Science Fiction", "Nonfiction", "Fantasy", "Classic"}
print(genres_in_catalog)   # Duplicates removed automatically

genres_in_catalog.add("Memoir")
print("Fantasy" in genres_in_catalog)   # True — very fast lookup

# Set operations
fiction = {"Fantasy", "Science Fiction", "Fiction"}
nonfiction = {"Nonfiction", "Memoir", "History"}
all_genres = fiction | nonfiction   # union
overlap = fiction & nonfiction       # intersection (empty here)
print(all_genres)


# ─────────────────────────────────────────────
# PART E: List of Dicts (the bread-and-butter pattern)
# ─────────────────────────────────────────────

catalog = [
    {"title": "The Hobbit",      "author": "J.R.R. Tolkien",    "year": 1937, "available": True},
    {"title": "Dune",            "author": "Frank Herbert",      "year": 1965, "available": True},
    {"title": "Kindred",         "author": "Octavia Butler",     "year": 1979, "available": True},
    {"title": "Project Hail Mary", "author": "Andy Weir",        "year": 2021, "available": False},
    {"title": "Educated",        "author": "Tara Westover",      "year": 2018, "available": False},
]

# Print all available books
print("Available books:")
for book in catalog:
    if book["available"]:
        print(f"  ✅ {book['title']} ({book['year']})")


# ─────────────────────────────────────────────
# EXERCISE
# ─────────────────────────────────────────────

# Use the `catalog` list of dicts above for exercises 2–4.

# 1. Start with this list of genres — some are duplicated.
#    Use a set to get only the unique genres, then print them sorted.
genre_list = ["Fantasy", "Sci-Fi", "Fantasy", "Nonfiction", "Sci-Fi", "Classic", "Memoir", "Fantasy"]
# YOUR CODE HERE


# 2. Write a function `get_available_titles` that accepts a catalog (list of dicts)
#    and returns a LIST of title strings where available is True.

def get_available_titles(catalog):
    # YOUR CODE HERE
    pass

print(get_available_titles(catalog))  # ['The Hobbit', 'Dune', 'Kindred']


# 3. Write a function `books_by_decade` that accepts a catalog
#    and returns a DICTIONARY where:
#      - keys are decade strings like "1930s", "1960s", "2020s"
#      - values are lists of titles published in that decade
#    Hint: decade = (year // 10) * 10  →  then use f"{decade}s"

def books_by_decade(catalog):
    # YOUR CODE HERE
    pass

result = books_by_decade(catalog)
for decade, titles in sorted(result.items()):
    print(f"{decade}: {titles}")


# 4. CHALLENGE: Write a function `search_catalog` that accepts:
#       catalog (list of dicts), field (str), value
#    and returns a list of all books where book[field] == value.
#    It should work for ANY field, not just title.

def search_catalog(catalog, field, value):
    # YOUR CODE HERE
    pass

print(search_catalog(catalog, "available", True))
print(search_catalog(catalog, "author", "Andy Weir"))
