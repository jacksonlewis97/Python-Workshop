# INSTRUCTOR SOLUTIONS
# Keep this file private — share with students AFTER each module.

# ══════════════════════════════════════════════
# MODULE 1 — Variables
# ══════════════════════════════════════════════

my_title = "Ender's Game"
my_author = "Orson Scott Card"
my_year = 1985
my_rating = 4.7

print(f'"{my_title}" by {my_author} ({my_year}) — I rate it {my_rating}/5')

years_ago = 2025 - my_year
print(f"{my_title} was published {years_ago} years ago.")

bad_year = "2001"
good_year = int(bad_year)
print(good_year + 5)   # 2006


# ══════════════════════════════════════════════
# MODULE 2 — Functions
# ══════════════════════════════════════════════

def catalog_entry(title, author, year, genre):
    return f'[{genre}] "{title}" — {author}, {year}'

print(catalog_entry("Dune", "Frank Herbert", 1965, "Science Fiction"))


def is_classic(year, cutoff=1970):
    return year < cutoff

print(is_classic(1937))              # True
print(is_classic(2021))              # False
print(is_classic(1975, cutoff=1980)) # True


def late_fee(days_overdue, daily_rate=0.25):
    if days_overdue <= 0:
        return 0.0
    return round(days_overdue * daily_rate, 2)

print(late_fee(5))         # 1.25
print(late_fee(10, 0.50))  # 5.0
print(late_fee(-1))        # 0.0


# ══════════════════════════════════════════════
# MODULE 3 — Control Flow
# ══════════════════════════════════════════════

def genre_label(genre):
    if genre == "Science Fiction":
        return "🚀 Sci-Fi"
    elif genre == "Fantasy":
        return "🧙 Fantasy"
    elif genre == "Nonfiction":
        return "📖 Nonfiction"
    else:
        return "📚 Other"


book_data = [
    ("The Hobbit", 1937),
    ("Dune", 1965),
    ("Kindred", 1979),
    ("Pride and Prejudice", 1813),
    ("Project Hail Mary", 2021),
]

for title, year in book_data:
    if year > 1960:
        print(f"{title} ({year})")


def find_book(titles, search_term):
    for title in titles:
        if search_term.lower() in title.lower():
            return title
    return None


# ══════════════════════════════════════════════
# MODULE 4 — Collections
# ══════════════════════════════════════════════

genre_list = ["Fantasy", "Sci-Fi", "Fantasy", "Nonfiction", "Sci-Fi", "Classic", "Memoir", "Fantasy"]
unique_genres = sorted(set(genre_list))
for g in unique_genres:
    print(g)


catalog = [
    {"title": "The Hobbit",       "author": "J.R.R. Tolkien",    "year": 1937, "available": True},
    {"title": "Dune",             "author": "Frank Herbert",      "year": 1965, "available": True},
    {"title": "Kindred",          "author": "Octavia Butler",     "year": 1979, "available": True},
    {"title": "Project Hail Mary","author": "Andy Weir",          "year": 2021, "available": False},
    {"title": "Educated",         "author": "Tara Westover",      "year": 2018, "available": False},
]


def get_available_titles(catalog):
    return [b["title"] for b in catalog if b["available"]]


def books_by_decade(catalog):
    result = {}
    for book in catalog:
        decade = (book["year"] // 10) * 10
        key = f"{decade}s"
        if key not in result:
            result[key] = []
        result[key].append(book["title"])
    return result


def search_catalog(catalog, field, value):
    return [b for b in catalog if b.get(field) == value]


# ══════════════════════════════════════════════
# MODULE 5 — Classes
# ══════════════════════════════════════════════

class Book:
    def __init__(self, title, author, year, genre, page_count=None):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.page_count = page_count
        self.available = True

    def __str__(self):
        status = "✅" if self.available else "❌"
        pages = f" | {self.page_count} pages" if self.page_count else ""
        return f'{status} "{self.title}" by {self.author} ({self.year}) [{self.genre}]{pages}'

    def check_out(self):
        if self.available:
            self.available = False
            print(f'"{self.title}" has been checked out.')
        else:
            print(f'"{self.title}" is already checked out.')

    def return_book(self):
        self.available = True
        print(f'"{self.title}" has been returned. Thank you!')

    def summary(self):
        return f'"{self.title}" — {self.author}, {self.year}'


class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.checked_out = []

    def check_out_book(self, book):
        if book.available:
            book.check_out()
            self.checked_out.append(book)
        else:
            print(f'Sorry, "{book.title}" is not available.')

    def return_book(self, book):
        if book in self.checked_out:
            book.return_book()
            self.checked_out.remove(book)
        else:
            print(f'"{book.title}" is not in your checked-out list.')

    def __str__(self):
        return f"{self.name} (ID: {self.member_id}) — {len(self.checked_out)} book(s) checked out"

    def total_fines(self, daily_rate=0.25, days_overdue=7):
        return round(len(self.checked_out) * daily_rate * days_overdue, 2)


# ══════════════════════════════════════════════
# MODULE 6 — File I/O
# ══════════════════════════════════════════════

import csv
import os


def load_members(filepath):
    members = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["member_id"] = int(row["member_id"])
            row["books_checked_out"] = int(row["books_checked_out"])
            members.append(row)
    return members


def catalog_report(books, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        for book in books:
            icon = "✅ Available " if book["available"] else "❌ Checked Out"
            f.write(f'[{icon}]  "{book["title"]}" by {book["author"]} ({book["year"]})\n')


def load_books_from_csv(filepath):
    books = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["year"] = int(row["year"])
            row["available"] = row["available"] == "True"
            books.append(row)
    return books


def save_books_to_csv(books, filepath):
    if not books:
        return
    fieldnames = books[0].keys()
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(books)


def add_book_to_catalog(filepath, title, author, year, genre):
    books = load_books_from_csv(filepath)
    new_book = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre,
        "available": True
    }
    books.append(new_book)
    save_books_to_csv(books, filepath)
    return books
