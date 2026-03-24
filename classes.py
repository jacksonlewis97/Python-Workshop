# Module 5 — Classes & Objects
# Theme: Modeling a Book and a Library

# ─────────────────────────────────────────────
# WHY CLASSES?
#
# So far we've used dictionaries to represent books.
# Dictionaries work, but they have no behavior — just data.
#
# A CLASS bundles data (attributes) AND behavior (methods) together.
# An OBJECT is one specific instance of a class.
#
# Real-world analogy:
#   Class  →  the concept of a "book" (blueprint)
#   Object →  the specific copy of Dune on shelf 4B
# ─────────────────────────────────────────────


# ─────────────────────────────────────────────
# PART A: Defining a Class
# ─────────────────────────────────────────────

class Book:
    """Represents a single book in the library catalog."""

    def __init__(self, title, author, year, genre):
        """
        __init__ is the constructor — it runs when you create a new Book.
        'self' refers to THIS specific object.
        """
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.available = True    # All new books start as available

    def __str__(self):
        """
        __str__ controls what prints when you do print(book).
        Dunder (double-underscore) methods are Python's built-in hooks.
        """
        status = "✅" if self.available else "❌"
        return f'{status} "{self.title}" by {self.author} ({self.year}) [{self.genre}]'

    def check_out(self):
        """Mark the book as checked out."""
        if self.available:
            self.available = False
            print(f'"{self.title}" has been checked out.')
        else:
            print(f'"{self.title}" is already checked out.')

    def return_book(self):
        """Mark the book as returned."""
        self.available = True
        print(f'"{self.title}" has been returned. Thank you!')

    def summary(self):
        """Return a short one-line string for catalog listings."""
        return f'"{self.title}" — {self.author}, {self.year}'


# Create objects (instances of the Book class)
hobbit = Book("The Hobbit", "J.R.R. Tolkien", 1937, "Fantasy")
dune   = Book("Dune", "Frank Herbert", 1965, "Science Fiction")

print(hobbit)
print(dune)

hobbit.check_out()
print(hobbit)

hobbit.return_book()
print(hobbit)


# ─────────────────────────────────────────────
# PART B: A Class That Contains Other Objects
# ─────────────────────────────────────────────

class Library:
    """Manages a collection of Books."""

    def __init__(self, name):
        self.name = name
        self.catalog = []       # list of Book objects

    def add_book(self, book):
        """Add a Book object to the catalog."""
        self.catalog.append(book)
        print(f'Added: {book.summary()}')

    def show_catalog(self):
        """Print all books in the catalog."""
        print(f"\n📚 {self.name} — Catalog ({len(self.catalog)} books)")
        print("-" * 50)
        for book in self.catalog:
            print(f"  {book}")
        print()

    def available_books(self):
        """Return a list of all available Book objects."""
        return [b for b in self.catalog if b.available]

    def find_by_author(self, author_name):
        """Return all books by a given author (case-insensitive)."""
        return [b for b in self.catalog if author_name.lower() in b.author.lower()]


# Build a small library
lib = Library("Springfield Public Library")
lib.add_book(hobbit)
lib.add_book(dune)
lib.add_book(Book("Kindred", "Octavia Butler", 1979, "Science Fiction"))
lib.add_book(Book("Educated", "Tara Westover", 2018, "Memoir"))

lib.show_catalog()

dune.check_out()
lib.show_catalog()

print("Available books:")
for b in lib.available_books():
    print(f"  {b.summary()}")


# ─────────────────────────────────────────────
# EXERCISE
# ─────────────────────────────────────────────

# 1. Add a `page_count` attribute to the Book class above.
#    Make it an optional parameter with a default of None.
#    Update __str__ to show the page count if it is known.


# 2. Create a `Member` class with:
#       Attributes: name (str), member_id (int), checked_out (list of Book objects)
#       Methods:
#           check_out_book(book)   — calls book.check_out() and adds to self.checked_out
#                                    (only if book is available; print a message if not)
#           return_book(book)      — calls book.return_book() and removes from self.checked_out
#           __str__                — e.g. "Alice Nguyen (ID: 1001) — 2 book(s) checked out"

class Member:
    def __init__(self, name, member_id):
        # YOUR CODE HERE
        pass

    def check_out_book(self, book):
        # YOUR CODE HERE
        pass

    def return_book(self, book):
        # YOUR CODE HERE
        pass

    def __str__(self):
        # YOUR CODE HERE
        pass


# Test your Member class
alice = Member("Alice Nguyen", 1001)
alice.check_out_book(hobbit)
alice.check_out_book(hobbit)   # Should say it's not available
print(alice)

alice.return_book(hobbit)
print(alice)


# 3. CHALLENGE: Add a `total_fines` method to Member.
#    It should accept a daily_rate (default 0.25) and a days_overdue per book (default 7)
#    and return the total fine for all currently checked-out books.
