"""Educational demonstrations of APP lab concepts used by LibraSys."""
from collections import Counter
from abc import ABC, abstractmethod
from threading import Thread, Lock
from queue import Queue
import csv
import io
import numpy as np


# Classes, constructors, inheritance, multiple inheritance and polymorphism
class LibraryItem(ABC):
    def __init__(self, title):
        self.title = title

    @abstractmethod
    def describe(self):
        pass


class Book(LibraryItem):
    def describe(self):
        return f"Book: {self.title}"


class ReferenceBook(LibraryItem):
    def describe(self):
        return f"Reference book (library use): {self.title}"


class Person:
    def __init__(self, name):
        self.name = name


class LibraryRole:
    def role(self):
        return "Library user"


class Member(Person, LibraryRole):
    def role(self):
        return f"{self.name}: registered member"


class Librarian(Person, LibraryRole):
    def role(self):
        return f"{self.name}: librarian"


def run_concept_demos():
    output = []

    # Dictionary, tuple, set and functions
    book_words = ["python", "database", "python", "library", "book", "python", "book"]
    frequencies = dict(Counter(book_words))
    sorted_words = sorted(frequencies.items(), key=lambda item: item[1], reverse=True)
    book_record = ("Python Crash Course", "Eric Matthes", 4)
    categories = {"Programming", "Fiction", "Biography"}
    categories.add("Science")
    categories.discard("Biography")
    output.append(("Dictionary", f"Word frequency: {frequencies}; sorted: {sorted_words}"))
    output.append(("Tuple", f"Sample book record: {book_record}; title index 0 = {book_record[0]}"))
    output.append(("Set", f"Unique categories after add/remove: {sorted(categories)}"))

    # Iterator and generator
    sample_books = ["Python Crash Course", "Clean Code", "The Alchemist"]
    iterator = iter(sample_books)
    first_two = [next(iterator), next(iterator)]

    def available_books(items):
        for item in items:
            yield item

    generated = list(available_books(sample_books))
    output.append(("Iterator", f"Read one record at a time; first two: {first_two}"))
    output.append(("Generator", f"Generated book list: {generated}"))

    # NumPy vectorized analysis and CSV in-memory processing
    marks = np.array([[78, 82, 91], [65, 72, 68], [90, 88, 95]], dtype=float)
    grace_marks = marks + 5
    totals = grace_marks.sum(axis=1)
    averages = grace_marks.mean(axis=1)
    highest = grace_marks.max(axis=0)
    normalized = (grace_marks - grace_marks.min()) / (grace_marks.max() - grace_marks.min())
    buffer = io.StringIO()
    np.savetxt(buffer, grace_marks, delimiter=",", fmt="%.1f")
    buffer.seek(0)
    csv_array = np.loadtxt(buffer, delimiter=",")
    output.append(("NumPy + CSV", f"Marks matrix + 5 grace marks: {grace_marks.tolist()}; totals: {totals.tolist()}; averages: {averages.round(2).tolist()}; subject highs: {highest.tolist()}; normalized range: 0 to 1; CSV shape: {csv_array.shape}"))

    # Classes, constructors, abstraction, inheritance and polymorphism
    items = [Book("Clean Code"), ReferenceBook("Dictionary of Computer Science")]
    descriptions = [item.describe() for item in items]
    people = [Member("Asha"), Librarian("Ravi")]
    roles = [person.role() for person in people]
    output.append(("Classes / OOP", f"Constructor-created objects: {descriptions}; multiple inheritance roles: {roles}"))

    # Complex number class
    class ComplexNumber:
        def __init__(self, real_part, img_part):
            self.real_part = real_part
            self.img_part = img_part
        def __add__(self, other):
            return ComplexNumber(self.real_part + other.real_part,
                                 self.img_part + other.img_part)
        def __str__(self):
            return f"{self.real_part} + {self.img_part}i"
    c1, c2 = ComplexNumber(3, 4), ComplexNumber(2, 5)
    output.append(("Complex numbers", f"({c1}) + ({c2}) = {c1 + c2}"))

    # Threads
    thread_messages = []
    lock = Lock()
    def background_task(label):
        with lock:
            thread_messages.append(f"{label} completed")
    threads = [Thread(target=background_task, args=(f"Background task {i}",)) for i in range(1, 4)]
    for thread in threads: thread.start()
    for thread in threads: thread.join()
    output.append(("Threads", f"Three concurrent background tasks: {sorted(thread_messages)}"))

    # Producer-consumer concurrency using a bounded queue
    market = Queue(maxsize=2)
    consumed = []
    def producer():
        for vegetable in ["Carrot", "Beans", "Tomato"]:
            market.put(vegetable)
        market.put(None)
    def consumer():
        while True:
            vegetable = market.get()
            if vegetable is None:
                market.task_done()
                break
            consumed.append(vegetable)
            market.task_done()
    producer_thread = Thread(target=producer)
    consumer_thread = Thread(target=consumer)
    producer_thread.start(); consumer_thread.start()
    producer_thread.join(); consumer_thread.join()
    output.append(("Concurrency", f"Producer-consumer queue (capacity 2) consumed: {consumed}"))

    # SQLite is the live application database; MongoDB is optional in mongodb_demo.py
    output.append(("Database connectivity", "SQLite powers live CRUD for books, members and issue/return transactions. Optional MongoDB example is in mongodb_demo.py."))
    return output
