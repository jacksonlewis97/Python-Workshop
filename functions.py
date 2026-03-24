# Module 2 — Functions
# Theme: Reusable tools for the library system

# ─────────────────────────────────────────────
# WHY FUNCTIONS?
#
# Without functions, if you want to print a book summary in three places,
# you copy-paste the same code three times. If you need to change it, you
# must find and update every copy — and usually miss one.
#
# A function is a named, reusable block of code.
# Write it once, call it anywhere.
# ─────────────────────────────────────────────


# ─────────────────────────────────────────────
# PART A: Defining and Calling a Function
# ─────────────────────────────────────────────

def greet_library():
    """Print a welcome message."""
    print("Welcome to the Springfield Public Library!")
    print("Ask a librarian if you need help.")

# Nothing happens until you CALL the function
greet_library()
greet_library()   # Can call it as many times as you like


# ─────────────────────────────────────────────
# PART B: Parameters and Arguments
# ─────────────────────────────────────────────

def greet_member(name):
    """Welcome a specific library member by name."""
    print(f"Welcome back, {name}! Enjoy your visit.")

greet_member("Alice")
greet_member("Ben")


# ─────────────────────────────────────────────
# PART C: Return Values
# ─────────────────────────────────────────────

# Functions can CALCULATE something and hand it back to the caller.

def book_summary(title, author, year):
    """Return a formatted one-line summary of a book."""
    return f'"{title}" by {author} ({year})'

summary = book_summary("Dune", "Frank Herbert", 1965)
print(summary)

# The return value can be used directly in other expressions
print("Now reading: " + book_summary("The Hobbit", "J.R.R. Tolkien", 1937))


# ─────────────────────────────────────────────
# PART D: Default Parameters
# ─────────────────────────────────────────────

# Parameters can have a default value so callers can omit them.

def check_out_book(title, days=14):
    """Print a checkout confirmation. Default loan period is 14 days."""
    print(f'Checked out: "{title}" — due in {days} days.')

check_out_book("Educated")           # Uses default: 14 days
check_out_book("Educated", days=7)   # Override: 7 days


# ─────────────────────────────────────────────
# PART E: Multiple Return Values
# ─────────────────────────────────────────────

def availability_status(available):
    """Return a status label and an emoji for a book's availability."""
    if available:
        return "Available", "✅"
    else:
        return "Checked Out", "❌"

status, icon = availability_status(True)
print(f"{icon} {status}")

status, icon = availability_status(False)
print(f"{icon} {status}")


# ─────────────────────────────────────────────
# PART F: Calling Functions from Other Functions
# ─────────────────────────────────────────────

def display_book(title, author, year, available):
    """Print a full, formatted book entry."""
    summary = book_summary(title, author, year)   # reuse our earlier function!
    status, icon = availability_status(available)
    print(f"{icon}  {summary}  [{status}]")

display_book("Project Hail Mary", "Andy Weir", 2021, False)
display_book("Braiding Sweetgrass", "Robin Wall Kimmerer", 2013, True)


# ─────────────────────────────────────────────
# EXERCISE — Write your own functions
# ─────────────────────────────────────────────

# 1. Write a function called `catalog_entry` that accepts:
#       title (str), author (str), year (int), genre (str)
#    and RETURNS a string in this format:
#       [Fantasy] "The Hobbit" — J.R.R. Tolkien, 1937

def catalog_entry(title, author, year, genre):
    # YOUR CODE HERE
    pass

print(catalog_entry("Dune", "Frank Herbert", 1965, "Science Fiction"))
# Expected: [Science Fiction] "Dune" — Frank Herbert, 1965


# 2. Write a function called `is_classic` that accepts a year (int)
#    and returns True if the book was published before 1970, False otherwise.
#    Use a default cutoff year of 1970, but allow it to be changed.

def is_classic(year, cutoff=1970):
    # YOUR CODE HERE
    pass

print(is_classic(1937))   # True
print(is_classic(2021))   # False
print(is_classic(1975, cutoff=1980))  # True


# 3. CHALLENGE: Write a function `late_fee` that accepts:
#       days_overdue (int), daily_rate (float, default=0.25)
#    and returns the total fine rounded to 2 decimal places.
#    If days_overdue is 0 or negative, return 0.0.

def late_fee(days_overdue, daily_rate=0.25):
    # YOUR CODE HERE
    pass

print(late_fee(5))        # 1.25
print(late_fee(10, 0.50)) # 5.0
print(late_fee(-1))       # 0.0
