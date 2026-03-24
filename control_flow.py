# Module 3 — Control Flow (if/elif/else, loops)
# Theme: Making decisions and repeating tasks in the library

# ─────────────────────────────────────────────
# PART A: if / elif / else
# ─────────────────────────────────────────────

def checkout_status(books_checked_out, limit=5):
    """Tell a member whether they can check out more books."""
    if books_checked_out == 0:
        print("You have no books checked out. Browse away!")
    elif books_checked_out < limit:
        remaining = limit - books_checked_out
        print(f"You have {books_checked_out} book(s) out. You can check out {remaining} more.")
    else:
        print(f"You've hit the {limit}-book limit. Return something first!")

checkout_status(0)
checkout_status(3)
checkout_status(5)


# ─────────────────────────────────────────────
# PART B: Comparison and Boolean Operators
# ─────────────────────────────────────────────

year = 1965
genre = "Science Fiction"

# Comparisons: ==  !=  <  >  <=  >=
print(year < 1970)        # True
print(year == 2021)       # False

# Boolean operators: and, or, not
print(year < 1970 and genre == "Science Fiction")   # True — both must be true
print(year < 1970 or genre == "Fantasy")            # True — at least one is true
print(not (year < 1970))                            # False — flips the result


# ─────────────────────────────────────────────
# PART C: for Loops
# ─────────────────────────────────────────────

titles = ["The Hobbit", "Dune", "Kindred", "Educated"]

# Loop over every item in a list
for title in titles:
    print(f"  • {title}")

print("---")

# range() generates a sequence of numbers
for i in range(1, 6):
    print(f"Page {i}")

print("---")

# enumerate() gives you index AND value at the same time
for index, title in enumerate(titles, start=1):
    print(f"{index}. {title}")


# ─────────────────────────────────────────────
# PART D: while Loops
# ─────────────────────────────────────────────

# while loops repeat AS LONG AS a condition is true.
# Use them when you do not know in advance how many iterations you need.

# Simulate waiting for a book return
days_waited = 0
book_returned = False

while not book_returned:
    days_waited += 1
    if days_waited >= 3:
        book_returned = True

print(f"Book returned after {days_waited} day(s).")


# ─────────────────────────────────────────────
# PART E: break and continue
# ─────────────────────────────────────────────

books = ["The Hobbit", "Dune", "DAMAGED", "Kindred", "Educated"]

print("Processing returns:")
for book in books:
    if book == "DAMAGED":
        print(f"  ⚠️  Damaged book found — stopping processing.")
        break                    # exit the loop immediately
    print(f"  ✅ Returned: {book}")

print("---")

print("Available titles:")
availability = [True, False, True, True, False]
for i, available in enumerate(availability):
    if not available:
        continue                 # skip this iteration, go to the next
    print(f"  {books[i]}")


# ─────────────────────────────────────────────
# EXERCISE
# ─────────────────────────────────────────────

# 1. Write a function `genre_label` that accepts a genre string and returns:
#       "🚀 Sci-Fi"   if genre is "Science Fiction"
#       "🧙 Fantasy"  if genre is "Fantasy"
#       "📖 Nonfiction" if genre is "Nonfiction"
#       "📚 Other"    for anything else

def genre_label(genre):
    # YOUR CODE HERE
    pass

print(genre_label("Fantasy"))          # 🧙 Fantasy
print(genre_label("Science Fiction"))  # 🚀 Sci-Fi
print(genre_label("Mystery"))          # 📚 Other


# 2. Loop through the list below and print ONLY the books published after 1960.
book_data = [
    ("The Hobbit", 1937),
    ("Dune", 1965),
    ("Kindred", 1979),
    ("Pride and Prejudice", 1813),
    ("Project Hail Mary", 2021),
]

# YOUR CODE HERE


# 3. CHALLENGE: Write a function `find_book` that accepts a list of titles
#    and a search term (string). Loop through the list and return the FIRST
#    title that contains the search term (case-insensitive).
#    Return None if no match is found.

def find_book(titles, search_term):
    # YOUR CODE HERE
    pass

my_titles = ["The Hobbit", "Dune", "Kindred", "Educated", "The Midnight Library"]
print(find_book(my_titles, "the"))       # "The Hobbit" (first match)
print(find_book(my_titles, "xyz"))       # None
