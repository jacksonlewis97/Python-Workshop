# Module 1 — Variables & Data Types
# Theme: Describing a book in the library catalog

# ─────────────────────────────────────────────
# PART A: Basic Variables
# ─────────────────────────────────────────────

# A variable is a named container for a value.
# Python figures out the data type automatically — no need to declare it.

title = "The Hobbit"          # str  (string — text)
author = "J.R.R. Tolkien"     # str
year = 1937                   # int  (whole number)
rating = 4.8                  # float (decimal number)
available = True              # bool (True or False)

print(title)
print(type(title))   # <class 'str'>
print(type(year))    # <class 'int'>
print(type(rating))  # <class 'float'>
print(type(available))  # <class 'bool'>


# ─────────────────────────────────────────────
# PART B: String Operations
# ─────────────────────────────────────────────

# Concatenation (joining strings)
label = title + " by " + author
print(label)

# f-strings (the modern, readable way to build strings)
summary = f'"{title}" was published in {year} by {author}.'
print(summary)

# Useful string methods
print(title.upper())         # THE HOBBIT
print(title.lower())         # the hobbit
print(title.replace("Hobbit", "Dragon"))
print(len(title))            # number of characters


# ─────────────────────────────────────────────
# PART C: Numbers & Math
# ─────────────────────────────────────────────

books_on_shelf = 42
books_checked_out = 7
total_books = books_on_shelf + books_checked_out

print(f"Total: {total_books}")
print(f"Percent available: {books_on_shelf / total_books * 100:.1f}%")

# Integer division and remainder
print(10 // 3)   # 3  (floor division)
print(10 % 3)    # 1  (remainder / modulo)


# ─────────────────────────────────────────────
# PART D: Type Conversion
# ─────────────────────────────────────────────

# Sometimes data arrives as the wrong type (common with user input or CSV files)
year_as_string = "1937"
print(type(year_as_string))         # str

year_as_int = int(year_as_string)
print(type(year_as_int))            # int
print(year_as_int + 10)             # math now works: 1947

# Convert number to string
print("Published in " + str(year))

# Convert string to float
price = float("9.99")
print(price + 1)    # 10.99


# ─────────────────────────────────────────────
# EXERCISE — Fill in the blanks
# ─────────────────────────────────────────────

# 1. Create variables to describe YOUR favorite book.
#    Include: title (str), author (str), year (int), and a rating you would give it (float).

my_title = ???
my_author = ???
my_year = ???
my_rating = ???

# 2. Use an f-string to print a one-sentence description.
print(???)

# 3. Calculate and print how many years ago the book was published.
#    Hint: Use 2025 as "today".
years_ago = ???
print(f"{my_title} was published {years_ago} years ago.")

# 4. The year was accidentally stored as a string below. Convert it to an int.
bad_year = "2001"
good_year = ???
print(good_year + 5)   # Should print 2006
