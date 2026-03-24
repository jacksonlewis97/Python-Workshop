# Module 6 — File I/O
# Theme: Loading and saving the library catalog from/to CSV

import csv
import os

# ─────────────────────────────────────────────
# PART A: Reading a Text File
# ─────────────────────────────────────────────

# Always use a 'with' block — it closes the file automatically, even if an error occurs.

notes_path = "data/notes.txt"

# First, let's write something so we have a file to read
with open(notes_path, "w") as f:
    f.write("Library System Notes\n")
    f.write("====================\n")
    f.write("Remember to run the monthly overdue report.\n")
    f.write("New books arrive every Tuesday.\n")

# Now read it back
with open(notes_path, "r") as f:
    content = f.read()         # Read entire file as one string
    print(content)

# Read line by line (better for large files)
with open(notes_path, "r") as f:
    for line in f:
        print(line.strip())    # .strip() removes the trailing newline character


# ─────────────────────────────────────────────
# PART B: Reading a CSV with the csv module
# ─────────────────────────────────────────────

def load_books_from_csv(filepath):
    """
    Read a CSV file and return a list of dictionaries.
    Each dict represents one book row.
    """
    books = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)    # DictReader uses the header row as keys
        for row in reader:
            # CSV stores everything as strings — convert types as needed
            row["year"] = int(row["year"])
            row["available"] = row["available"] == "True"
            books.append(row)
    return books

catalog = load_books_from_csv("data/books.csv")

print(f"Loaded {len(catalog)} books.")
for book in catalog[:3]:   # Preview the first 3
    print(f"  {book['title']} — {book['author']} ({book['year']})")


# ─────────────────────────────────────────────
# PART C: Writing a CSV
# ─────────────────────────────────────────────

def save_books_to_csv(books, filepath):
    """
    Write a list of book dicts back to a CSV file.
    """
    if not books:
        print("Nothing to save.")
        return

    fieldnames = books[0].keys()   # Get column names from the first book

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)

    print(f"Saved {len(books)} books to {filepath}.")

# Make a small change and save
catalog[0]["available"] = False    # Check out The Hobbit
save_books_to_csv(catalog, "data/books_updated.csv")

# Verify by reloading
reloaded = load_books_from_csv("data/books_updated.csv")
print(f"The Hobbit available: {reloaded[0]['available']}")   # Should be False


# ─────────────────────────────────────────────
# PART D: Handling Missing Files Gracefully
# ─────────────────────────────────────────────

def safe_load_books(filepath):
    """Load books, returning an empty list if the file doesn't exist."""
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}. Starting with empty catalog.")
        return []
    return load_books_from_csv(filepath)

books = safe_load_books("data/does_not_exist.csv")   # Won't crash
print(f"Books loaded: {len(books)}")


# ─────────────────────────────────────────────
# EXERCISE
# ─────────────────────────────────────────────

# 1. Write a function `load_members` that reads data/members.csv
#    and returns a list of dicts.
#    Convert member_id to int and books_checked_out to int.

def load_members(filepath):
    # YOUR CODE HERE
    pass

members = load_members("data/members.csv")
if members:
    print(f"Loaded {len(members)} members.")
    print(members[0])  # Should show Alice's data with ints


# 2. Write a function `catalog_report` that accepts a list of book dicts
#    and writes a plain text file called "data/catalog_report.txt".
#    Each line should follow this format:
#       [✅ Available]  "The Hobbit" by J.R.R. Tolkien (1937)
#       [❌ Checked Out] "Project Hail Mary" by Andy Weir (2021)

def catalog_report(books, output_path):
    # YOUR CODE HERE
    pass

full_catalog = load_books_from_csv("data/books.csv")
catalog_report(full_catalog, "data/catalog_report.txt")

# Confirm it worked
with open("data/catalog_report.txt", "r") as f:
    print(f.read())


# 3. CHALLENGE: Write a function `add_book_to_catalog` that:
#    - Loads the current books.csv
#    - Appends a new book dict to the list
#    - Saves it back to books.csv
#    - Returns the updated list

def add_book_to_catalog(filepath, title, author, year, genre):
    # YOUR CODE HERE
    pass

updated = add_book_to_catalog(
    "data/books.csv",
    "The Long Way to a Small, Angry Planet",
    "Becky Chambers",
    2014,
    "Science Fiction"
)
if updated:
    print(f"Catalog now has {len(updated)} books.")
