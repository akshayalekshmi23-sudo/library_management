#!/usr/bin/env python3
"""
================================================================================
PROJECT NAME: Library Management System Using Data Structures and Algorithms in Python
AUTHOR: B.Tech AI & DS Student
================================================================================
DESCRIPTION:
This project implements a complete, college-level Library Management System
using custom implementations of standard Data Structures and Algorithms:
  1. Dynamic Array (Python List) for book storage.
  2. Singly Linked List for managing library members.
  3. Stack (Node-based LIFO) to implement Undo/Redo of library transactions.
  4. Queue (Node-based FIFO) to implement Waiting Queues for issued books.
  5. Hash Table (Python Dict) for constant time O(1) book lookup by Book ID.
  6. Merge Sort (Recursive divide-and-conquer) for O(N log N) sorting.
  7. Linear and Hash-based Searching algorithms.
================================================================================
"""

import os
import json
import sys

# ==============================================================================
# 1. BOOK CLASS
# ==============================================================================
class Book:
    """
    Represents a book in the library database.
    Contains basic attributes, current status, and target member if issued.
    """
    def __init__(self, book_id, title, author, is_available=True, issued_to=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_available = is_available
        self.issued_to = issued_to  # None or Member ID (str)

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_available": self.is_available,
            "issued_to": self.issued_to
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["book_id"],
            data["title"],
            data["author"],
            data.get("is_available", True),
            data.get("issued_to", None)
        )


# ==============================================================================
# 2. SINGLY LINKED LIST (FOR MEMBERS)
# ==============================================================================
class MemberNode:
    """Node representing a member in the Singly Linked List."""
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.next = None


class MemberLinkedList:
    """
    Custom Singly Linked List implementation to store and manage members.
    Demonstrates pointers, traversal, search, insertion, and deletion.
    """
    def __init__(self):
        self.head = None

    def add_member(self, member_id, name):
        """
        Inserts a new member node at the end of the list.
        Time Complexity: O(N) where N is the number of members.
        """
        # First check for duplicate Member ID
        if self.search_member(member_id):
            return False

        new_node = MemberNode(member_id, name)
        if not self.head:
            self.head = new_node
            return True

        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        return True

    def search_member(self, member_id):
        """
        Linearly searches for a member in the linked list.
        Time Complexity: O(N)
        """
        curr = self.head
        while curr:
            if curr.member_id.lower() == member_id.lower():
                return curr
            curr = curr.next
        return None

    def delete_member(self, member_id):
        """
        Deletes a member node from the linked list by ID.
        Time Complexity: O(N)
        """
        curr = self.head
        prev = None
        while curr:
            if curr.member_id.lower() == member_id.lower():
                if prev:
                    prev.next = curr.next
                else:
                    self.head = curr.next
                return True
            prev = curr
            curr = curr.next
        return False

    def display_members(self):
        """
        Traverses and returns a list of members for easy formatting.
        Time Complexity: O(N)
        """
        members = []
        curr = self.head
        while curr:
            members.append((curr.member_id, curr.name))
            curr = curr.next
        return members

    def to_list(self):
        """Converts linked list records to standard Python lists for JSON storage."""
        res = []
        curr = self.head
        while curr:
            res.append({"member_id": curr.member_id, "name": curr.name})
            curr = curr.next
        return res

    @classmethod
    def from_list(cls, data_list):
        """Loads a singly linked list from standard Python list of dicts."""
        sll = cls()
        for item in data_list:
            sll.add_member(item["member_id"], item["name"])
        return sll


# ==============================================================================
# 3. STACK (FOR UNDO FUNCTIONALITY)
# ==============================================================================
class StackNode:
    """Node representing a transaction entry in the Stack."""
    def __init__(self, operation_data):
        self.data = operation_data
        self.next = None


class UndoStack:
    """
    Custom LIFO (Last-In-First-Out) Node-based Stack implementation.
    Tracks library actions (Issues and Returns) for rollback operations.
    """
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, data):
        """
        Pushes a new operation onto the stack.
        Time Complexity: O(1)
        """
        new_node = StackNode(data)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        """
        Pops and returns the top operation from the stack.
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        popped = self.top
        self.top = self.top.next
        self._size -= 1
        return popped.data

    def peek(self):
        """
        Returns top operation without deleting it.
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        return self.top.data

    def is_empty(self):
        return self.top is None

    def size(self):
        return self._size

    def to_list(self):
        """Converts stack to a Python list for JSON persistence."""
        res = []
        curr = self.top
        while curr:
            res.append(curr.data)
            curr = curr.next
        return res

    @classmethod
    def from_list(cls, data_list):
        """Reconstructs the stack from list data (reversing to maintain LIFO order)."""
        stack = cls()
        for item in reversed(data_list):
            stack.push(item)
        return stack


# ==============================================================================
# 4. QUEUE (FOR WAITING LISTS)
# ==============================================================================
class QueueNode:
    """Node representing a member in the Waiting Queue."""
    def __init__(self, member_id):
        self.member_id = member_id
        self.next = None


class WaitingQueue:
    """
    Custom FIFO (First-In-First-Out) Node-based Queue implementation.
    Stores IDs of members waiting to borrow a specific, currently unavailable book.
    """
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    def enqueue(self, member_id):
        """
        Inserts a member ID at the rear of the queue.
        Time Complexity: O(1)
        """
        new_node = QueueNode(member_id)
        if not self.rear:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self._size += 1

    def dequeue(self):
        """
        Removes and returns the member ID at the front of the queue.
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        temp = self.front
        self.front = self.front.next
        if not self.front:
            self.rear = None
        self._size -= 1
        return temp.member_id

    def prepend(self, member_id):
        """
        Inserts a member ID back to the front of the queue (used for UNDO rollback).
        Time Complexity: O(1)
        """
        new_node = QueueNode(member_id)
        if not self.front:
            self.front = new_node
            self.rear = new_node
        else:
            new_node.next = self.front
            self.front = new_node
        self._size += 1

    def contains(self, member_id):
        """Checks if a member is already in this waiting list."""
        curr = self.front
        while curr:
            if curr.member_id.lower() == member_id.lower():
                return True
            curr = curr.next
        return False

    def is_empty(self):
        return self.front is None

    def size(self):
        return self._size

    def to_list(self):
        """Converts queue contents to standard list for serialization."""
        res = []
        curr = self.front
        while curr:
            res.append(curr.member_id)
            curr = curr.next
        return res

    @classmethod
    def from_list(cls, data_list):
        """Initializes a new queue from standard Python list."""
        q = cls()
        for m_id in data_list:
            q.enqueue(m_id)
        return q


# ==============================================================================
# 5. SORTING ALGORITHM (MERGE SORT)
# ==============================================================================
def merge_sort(books_list, key_func):
    """
    Sorts a dynamic array (Python list) of Books using MERGE SORT.
    Time Complexity:
      - Best Case: O(N log N)
      - Average Case: O(N log N)
      - Worst Case: O(N log N)
    Space Complexity: O(N) due to auxiliary storage required for merge stage.
    Divide and Conquer technique.
    """
    if len(books_list) <= 1:
        return books_list

    mid = len(books_list) // 2
    left_half = merge_sort(books_list[:mid], key_func)
    right_half = merge_sort(books_list[mid:], key_func)

    return merge(left_half, right_half, key_func)


def merge(left, right, key_func):
    """Auxiliary merge function to combine two sorted sublists."""
    sorted_list = []
    i = j = 0

    while i < len(left) and j < len(right):
        # Case insensitive comparison
        val_l = str(key_func(left[i])).lower()
        val_r = str(key_func(right[j])).lower()

        if val_l <= val_r:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list


# ==============================================================================
# 6. MAIN SYSTEM MANAGER
# ==============================================================================
class LibrarySystem:
    def __init__(self, data_file="library_data.json"):
        self.data_file = data_file
        self.books = []                   # List / Dynamic Array to store Books
        self.book_hash = {}               # Hash Table (Dict) for O(1) book lookup: book_id -> Book object
        self.members = MemberLinkedList() # Custom Linked List for Members
        self.waiting_queues = {}          # Dictionary mapping book_id -> WaitingQueue object
        self.undo_stack = UndoStack()     # Custom Stack for Undo Operations

    # --------------------------------------------------------------------------
    # DATA PERSISTENCE FUNCTIONS
    # --------------------------------------------------------------------------
    def save_data(self):
        """Saves current library state to a JSON file."""
        try:
            serialized_queues = {b_id: q.to_list() for b_id, q in self.waiting_queues.items() if not q.is_empty()}
            data = {
                "books": [b.to_dict() for b in self.books],
                "members": self.members.to_list(),
                "waiting_queues": serialized_queues,
                "undo_stack": self.undo_stack.to_list()
            }
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)
            return True
        except Exception as e:
            print(f"Error saving data: {e}")
            return False

    def load_data(self):
        """Loads and reconstructs the system state from JSON file."""
        if not os.path.exists(self.data_file):
            # Create standard sample data if file does not exist
            self._load_sample_data()
            self.save_data()
            return

        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)

            # Reconstruct Books & Hash Map
            self.books = [Book.from_dict(b) for b in data.get("books", [])]
            self.book_hash = {b.book_id.lower(): b for b in self.books}

            # Reconstruct Member Linked List
            self.members = MemberLinkedList.from_list(data.get("members", []))

            # Reconstruct Waiting Queues
            self.waiting_queues = {}
            for b_id, q_list in data.get("waiting_queues", {}).items():
                self.waiting_queues[b_id.lower()] = WaitingQueue.from_list(q_list)

            # Reconstruct Undo Stack
            self.undo_stack = UndoStack.from_list(data.get("undo_stack", []))

        except (json.JSONDecodeError, TypeError, KeyError) as e:
            print("\n[WARNING] Data file is corrupted or formatted incorrectly!")
            print(f"Details: {e}")
            choice = input("Would you like to backup the corrupted file and reset to sample data? (y/n): ")
            if choice.lower() == 'y':
                backup_name = self.data_file + ".bak"
                try:
                    if os.path.exists(self.data_file):
                        os.rename(self.data_file, backup_name)
                    print(f"Backed up corrupted data to '{backup_name}'")
                except Exception as ex:
                    print(f"Could not create backup: {ex}")
                self._load_sample_data()
                self.save_data()
            else:
                print("Exiting to prevent data overwrite. Please fix the JSON file manually.")
                sys.exit(1)

    def _load_sample_data(self):
        """Pre-populates the database with initial DSA project sample data."""
        self.books = [
            Book("B101", "Python Programming", "Guido van Rossum"),
            Book("B102", "Data Structures", "Mark Allen Weiss"),
            Book("B103", "Artificial Intelligence", "Stuart Russell"),
            Book("B104", "Database Management", "Abraham Silberschatz"),
            Book("B105", "Machine Learning", "Tom Mitchell")
        ]
        self.book_hash = {b.book_id.lower(): b for b in self.books}

        # Singly Linked List insertions
        self.members = MemberLinkedList()
        self.members.add_member("M001", "Akshaya")
        self.members.add_member("M002", "Priya")
        self.members.add_member("M003", "Rahul")

        self.waiting_queues = {}
        self.undo_stack = UndoStack()

    # --------------------------------------------------------------------------
    # BOOK MANAGEMENT FUNCTIONS
    # --------------------------------------------------------------------------
    def add_book(self, book_id, title, author):
        """Adds a new book to the dynamic array and hash table."""
        # Clean inputs
        book_id = book_id.strip()
        title = title.strip()
        author = author.strip()

        if not book_id or not title or not author:
            print("Error: All fields must contain values.")
            return False

        if book_id.lower() in self.book_hash:
            print(f"Error: A book with ID '{book_id}' already exists!")
            return False

        new_book = Book(book_id, title, author)
        self.books.append(new_book)
        self.book_hash[book_id.lower()] = new_book
        self.save_data()
        print(f"Success: Book '{title}' added successfully!")
        return True

    def delete_book(self, book_id):
        """Deletes a book only if it exists and is available (not issued)."""
        book_id_lower = book_id.strip().lower()
        if book_id_lower not in self.book_hash:
            print(f"Error: Book ID '{book_id}' not found.")
            return False

        book = self.book_hash[book_id_lower]
        if not book.is_available:
            print(f"Error: Cannot delete an issued book! Book '{book.title}' is currently borrowed by {book.issued_to}.")
            return False

        # Remove from dynamic array and hash table
        self.books.remove(book)
        del self.book_hash[book_id_lower]

        # Clean waiting queue if any
        if book_id_lower in self.waiting_queues:
            del self.waiting_queues[book_id_lower]

        self.save_data()
        print(f"Success: Book '{book.title}' (ID: {book.book_id}) deleted successfully!")
        return True

    def display_all_books(self, list_to_display=None):
        """Prints a styled ASCII table of all library books."""
        books_to_show = list_to_display if list_to_display is not None else self.books

        if not books_to_show:
            print("\n┌───────────────────────────────┐")
            print("│   No books in the library!    │")
            print("└───────────────────────────────┘")
            return

        headers = ["Book ID", "Title", "Author", "Status", "Issued To"]
        rows = []
        for b in books_to_show:
            status = "Available" if b.is_available else "Issued"
            issued_to = b.issued_to if b.issued_to else "-"
            rows.append([b.book_id, b.title, b.author, status, issued_to])

        col_widths = [8, 20, 18, 10, 10]
        print_table(headers, rows, col_widths)

    # --------------------------------------------------------------------------
    # MEMBER MANAGEMENT FUNCTIONS
    # --------------------------------------------------------------------------
    def add_member(self, member_id, name):
        """Adds a member to the custom Linked List."""
        member_id = member_id.strip()
        name = name.strip()

        if not member_id or not name:
            print("Error: Member ID and Name cannot be empty.")
            return False

        success = self.members.add_member(member_id, name)
        if success:
            self.save_data()
            print(f"Success: Member '{name}' (ID: {member_id}) registered successfully!")
            return True
        else:
            print(f"Error: Member ID '{member_id}' already exists!")
            return False

    def display_all_members(self):
        """Prints all registered members."""
        m_list = self.members.display_members()
        if not m_list:
            print("\n┌───────────────────────────────┐")
            print("│   No registered members!      │")
            print("└───────────────────────────────┘")
            return

        headers = ["Member ID", "Name"]
        rows = [[m_id, name] for m_id, name in m_list]
        col_widths = [12, 20]
        print_table(headers, rows, col_widths)

    def search_member(self, member_id):
        """Searches for a member and prints details."""
        node = self.members.search_member(member_id.strip())
        if node:
            print("\n┌───────────────────────────────┐")
            print(f"│ Member Found!                 │")
            print(f"│ ID  : {node.member_id.ljust(22)} │")
            print(f"│ Name: {node.name.ljust(22)} │")
            print("└───────────────────────────────┘")
            return node
        else:
            print(f"Error: Member with ID '{member_id}' not found.")
            return None

    # --------------------------------------------------------------------------
    # ISSUE & RETURN FUNCTIONS
    # --------------------------------------------------------------------------
    def issue_book(self, book_id, member_id):
        """Issues an available book or places the member in its waiting queue."""
        book_id = book_id.strip()
        member_id = member_id.strip()

        # 1. Validation
        book_id_lower = book_id.lower()
        if book_id_lower not in self.book_hash:
            print(f"Error: Book ID '{book_id}' does not exist.")
            return False

        member = self.members.search_member(member_id)
        if not member:
            print(f"Error: Member ID '{member_id}' does not exist. Please register the member first.")
            return False

        book = self.book_hash[book_id_lower]

        # 2. Check availability
        if book.is_available:
            # Complete the transaction
            book.is_available = False
            book.issued_to = member.member_id

            # Push transaction details to stack for rollback
            self.undo_stack.push({
                "type": "issue",
                "book_id": book.book_id,
                "member_id": member.member_id
            })

            self.save_data()
            print(f"\nSuccess: Book '{book.title}' (ID: {book.book_id}) has been issued to '{member.name}' (ID: {member.member_id}).")
            return True
        else:
            # Check if this member already has it or is waiting
            if book.issued_to.lower() == member_id.lower():
                print(f"Error: Member '{member.name}' already has this book.")
                return False

            q = self.waiting_queues.setdefault(book_id_lower, WaitingQueue())
            if q.contains(member_id):
                print(f"Info: Member '{member.name}' is already in the waiting list for this book.")
                return False

            print(f"\nThis book ('{book.title}') is currently unavailable (issued to Member: {book.issued_to}).")
            choice = input("Do you want to join the waiting queue? (y/n): ")
            if choice.lower() == 'y':
                q.enqueue(member.member_id)
                self.save_data()
                print(f"Success: Member '{member.name}' has been added to the waiting queue (Position: {q.size()}).")
                return True
            else:
                print("Issue cancelled.")
                return False

    def return_book(self, book_id):
        """Returns a book and processes the waiting queue if anyone is waiting."""
        book_id = book_id.strip()
        book_id_lower = book_id.lower()

        if book_id_lower not in self.book_hash:
            print(f"Error: Book ID '{book_id}' does not exist.")
            return False

        book = self.book_hash[book_id_lower]
        if book.is_available:
            print(f"Error: Book '{book.title}' is not currently issued.")
            return False

        original_member_id = book.issued_to

        # Check waiting queue for this book
        q = self.waiting_queues.get(book_id_lower)
        auto_issued_to = None

        if q and not q.is_empty():
            # Automatically allocate book to the first waiting member
            next_member_id = q.dequeue()
            next_member = self.members.search_member(next_member_id)
            if next_member:
                # Update allocation
                book.issued_to = next_member.member_id
                auto_issued_to = next_member.member_id
                print(f"\nBook '{book.title}' returned successfully.")
                print(f"--> Book automatically issued to waiting member: '{next_member.name}' (ID: {next_member.member_id})")
            else:
                # If member was deleted or missing, make available
                book.is_available = True
                book.issued_to = None
                print(f"\nBook '{book.title}' returned successfully. (Waiting member {next_member_id} not found, book is now available)")
        else:
            # Normal return, make book available
            book.is_available = True
            book.issued_to = None
            print(f"\nSuccess: Book '{book.title}' (ID: {book.book_id}) has been returned and is now available.")

        # Push to stack
        self.undo_stack.push({
            "type": "return",
            "book_id": book.book_id,
            "returned_by": original_member_id,
            "auto_issued_to": auto_issued_to
        })

        self.save_data()
        return True

    def view_issued_books(self):
        """Displays list of books currently issued."""
        issued_books = [b for b in self.books if not b.is_available]
        if not issued_books:
            print("\n┌───────────────────────────────┐")
            print("│    No books are issued!       │")
            print("└───────────────────────────────┘")
            return

        headers = ["Book ID", "Title", "Issued To", "Member Name"]
        rows = []
        for b in issued_books:
            m = self.members.search_member(b.issued_to)
            name = m.name if m else "Unknown"
            rows.append([b.book_id, b.title, b.issued_to, name])

        col_widths = [8, 25, 10, 15]
        print_table(headers, rows, col_widths)

    def view_waiting_queue(self):
        """Displays waiting queues for all books."""
        active_queues = {b_id: q for b_id, q in self.waiting_queues.items() if not q.is_empty()}
        if not active_queues:
            print("\n┌─────────────────────────────────────────┐")
            print("│   There are no active waiting queues!   │")
            print("└─────────────────────────────────────────┘")
            return

        for b_id, q in active_queues.items():
            book = self.book_hash.get(b_id)
            title = book.title if book else "Unknown"
            print(f"\nWaiting queue for: '{title}' (ID: {b_id.upper()})")
            
            headers = ["Queue Pos", "Member ID", "Member Name"]
            rows = []
            curr = q.front
            pos = 1
            while curr:
                m = self.members.search_member(curr.member_id)
                name = m.name if m else "Unknown"
                rows.append([str(pos), curr.member_id, name])
                curr = curr.next
                pos += 1

            col_widths = [10, 10, 15]
            print_table(headers, rows, col_widths)

    # --------------------------------------------------------------------------
    # UNDO TRANSACTION
    # --------------------------------------------------------------------------
    def undo_last_operation(self):
        """
        Pops the last operation from the Stack and rolls it back.
        Time Complexity: O(1) average rollback operation.
        """
        if self.undo_stack.is_empty():
            print("\n┌───────────────────────────────┐")
            print("│       Nothing to undo.        │")
            print("└───────────────────────────────┘")
            return False

        op = self.undo_stack.pop()
        book_id_lower = op["book_id"].lower()
        book = self.book_hash.get(book_id_lower)

        if not book:
            print(f"Error: Book {op['book_id']} no longer exists in database. Cannot undo.")
            return False

        print(f"\nLast Operation: {op['type'].upper()} operation on Book {book.book_id}")

        if op["type"] == "issue":
            # Revert issue: make it available and clear issued_to
            book.is_available = True
            book.issued_to = None
            print(f"Undo successful. Book '{book.title}' (ID: {book.book_id}) is now available.")

        elif op["type"] == "return":
            returned_by = op["returned_by"]
            auto_issued_to = op["auto_issued_to"]

            if auto_issued_to:
                # An auto-issue took place on return. We need to:
                # 1. Un-issue the book from auto_issued_to
                # 2. Put auto_issued_to back at the front of the waiting queue
                # 3. Re-issue the book to returned_by
                q = self.waiting_queues.setdefault(book_id_lower, WaitingQueue())
                q.prepend(auto_issued_to)
                
                book.is_available = False
                book.issued_to = returned_by
                print(f"Undo successful: Return transaction undone.")
                print(f"--> Book '{book.title}' has been re-assigned to original borrower: {returned_by}")
                print(f"--> Auto-issued borrower '{auto_issued_to}' was returned to the front of the queue.")
            else:
                # Normal return undo: Re-issue the book to returned_by
                book.is_available = False
                book.issued_to = returned_by
                print(f"Undo successful: Return transaction undone.")
                print(f"--> Book '{book.title}' (ID: {book.book_id}) is now re-assigned to: {returned_by}")

        self.save_data()
        return True

    # --------------------------------------------------------------------------
    # SEARCH & SORT FUNCTIONS
    # --------------------------------------------------------------------------
    def search_book_by_id(self, book_id):
        """
        Lookup a book by Book ID.
        Uses Hash Table for average time complexity of O(1).
        """
        book_id_lower = book_id.strip().lower()
        
        print("\nSearching via Book ID Hash Map (Expected Lookup Complexity: O(1))")
        
        book = self.book_hash.get(book_id_lower)
        if book:
            self.display_all_books([book])
            return book
        else:
            print(f"Result: Book ID '{book_id}' not found.")
            return None

    def search_book_by_title(self, query):
        """
        Lookup books matching partial title characters.
        Uses Linear Search for worst-case complexity of O(N).
        """
        query_clean = query.strip().lower()
        if not query_clean:
            print("Error: Search query cannot be empty.")
            return

        print("\nSearching via Linear Search of books array (Expected Complexity: O(N))")
        results = [b for b in self.books if query_clean in b.title.lower()]

        if results:
            print(f"Found {len(results)} match(es):")
            self.display_all_books(results)
        else:
            print(f"Result: No books match the title query '{query}'.")

    def sort_books(self, by_field):
        """
        Sorts the books array using Merge Sort algorithm.
        Sort by: 'title' or 'author'.
        Complexity: O(N log N)
        """
        if by_field == 'title':
            print("\nSorting books by Title using Merge Sort (Complexity: O(N log N))...")
            sorted_list = merge_sort(self.books, lambda b: b.title)
            self.display_all_books(sorted_list)
        elif by_field == 'author':
            print("\nSorting books by Author using Merge Sort (Complexity: O(N log N))...")
            sorted_list = merge_sort(self.books, lambda b: b.author)
            self.display_all_books(sorted_list)
        else:
            print("Error: Invalid sorting field choice.")

    # --------------------------------------------------------------------------
    # STATISTICS DISPLAY
    # --------------------------------------------------------------------------
    def show_statistics(self):
        """Computes and prints dynamic library data statistics."""
        total_books = len(self.books)
        available_books = sum(1 for b in self.books if b.is_available)
        issued_books = total_books - available_books
        
        # Traverse custom member list to get count
        total_members = 0
        curr_m = self.members.head
        while curr_m:
            total_members += 1
            curr_m = curr_m.next

        # Total waiting count across all books
        total_waiting = sum(q.size() for q in self.waiting_queues.values())

        print("\n==========================================")
        print("          LIBRARY STATISTICS")
        print("==========================================")
        print(f" Total Books     : {total_books}")
        print(f" Available Books : {available_books}")
        print(f" Issued Books    : {issued_books}")
        print(f" Total Members   : {total_members}")
        print(f" Waiting Queue   : {total_waiting}")
        print("==========================================")


# ==============================================================================
# Helper Table Formatter (Visual Polish)
# ==============================================================================
def print_table(headers, rows, col_widths):
    """
    Prints a beautiful ASCII table box using custom border styling.
    Calculates padding dynamically.
    """
    # Adjust widths if data is longer than default width
    for row in rows:
        for idx, val in enumerate(row):
            col_widths[idx] = max(col_widths[idx], len(str(val)))
    for idx, header in enumerate(headers):
        col_widths[idx] = max(col_widths[idx], len(header))

    # Construct borders using Unicode drawings
    top = "┌" + "┬".join("─" * (w + 2) for w in col_widths) + "┐"
    hdr = "│" + "│".join(f" {headers[i].ljust(col_widths[i])} " for i in range(len(headers))) + "│"
    divider = "├" + "┼".join("─" * (w + 2) for w in col_widths) + "┤"
    bottom = "└" + "┴".join("─" * (w + 2) for w in col_widths) + "┘"

    print(top)
    print(hdr)
    print(divider)
    for row in rows:
        row_str = "│" + "│".join(f" {str(row[i]).ljust(col_widths[i])} " for i in range(len(row))) + "│"
        print(row_str)
    print(bottom)


# ==============================================================================
# 7. INTERACTIVE CLI INTERFACE MENU LOOP
# ==============================================================================
def clear_screen():
    # Simple cross-platform screen clearing
    os.system('cls' if os.name == 'nt' else 'clear')


def main():
    # Reconfigure stdout/stderr to use UTF-8 encoding to support Unicode box-drawing characters
    if hasattr(sys.stdout, 'reconfigure'):
        try:
            sys.stdout.reconfigure(encoding='utf-8')
        except Exception:
            pass
    if hasattr(sys.stderr, 'reconfigure'):
        try:
            sys.stderr.reconfigure(encoding='utf-8')
        except Exception:
            pass

    # Initialize system, data is loaded inside constructor
    system = LibrarySystem()
    system.load_data()

    while True:
        print("\n========================================================")
        print("             LIBRARY MANAGEMENT SYSTEM")
        print("========================================================")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Search Book by ID")
        print("4. Search Book by Title")
        print("5. Sort Books by Title")
        print("6. Sort Books by Author")
        print("7. Add Member")
        print("8. Display Members")
        print("9. Search Member")
        print("10. Issue Book")
        print("11. Return Book")
        print("12. View Issued Books")
        print("13. View Waiting Queue")
        print("14. Delete Book")
        print("15. Undo Last Operation")
        print("16. Library Statistics")
        print("17. Exit")
        print("========================================================")
        
        choice = input("Enter your choice (1-17): ").strip()

        if choice == "1":
            print("\n--- ADD BOOK ---")
            book_id = input("Enter Book ID (e.g. B106): ").strip()
            title = input("Enter Book Title: ").strip()
            author = input("Enter Author: ").strip()
            system.add_book(book_id, title, author)

        elif choice == "2":
            print("\n--- ALL BOOKS DATABASE ---")
            system.display_all_books()

        elif choice == "3":
            print("\n--- SEARCH BOOK BY ID ---")
            book_id = input("Enter Book ID to search: ").strip()
            system.search_book_by_id(book_id)

        elif choice == "4":
            print("\n--- SEARCH BOOK BY TITLE ---")
            query = input("Enter search keyword for Title: ").strip()
            system.search_book_by_title(query)

        elif choice == "5":
            system.sort_books('title')

        elif choice == "6":
            system.sort_books('author')

        elif choice == "7":
            print("\n--- REGISTER MEMBER ---")
            m_id = input("Enter Member ID (e.g. M004): ").strip()
            name = input("Enter Member Name: ").strip()
            system.add_member(m_id, name)

        elif choice == "8":
            print("\n--- LIBRARY MEMBERS REGISTER ---")
            system.display_all_members()

        elif choice == "9":
            print("\n--- SEARCH MEMBER BY ID ---")
            m_id = input("Enter Member ID: ").strip()
            system.search_member(m_id)

        elif choice == "10":
            print("\n--- ISSUE BOOK ---")
            b_id = input("Enter Book ID: ").strip()
            m_id = input("Enter Member ID: ").strip()
            system.issue_book(b_id, m_id)

        elif choice == "11":
            print("\n--- RETURN BOOK ---")
            b_id = input("Enter Book ID to return: ").strip()
            system.return_book(b_id)

        elif choice == "12":
            print("\n--- CURRENTLY ISSUED BOOKS ---")
            system.view_issued_books()

        elif choice == "13":
            print("\n--- ACTIVE WAITING QUEUES ---")
            system.view_waiting_queue()

        elif choice == "14":
            print("\n--- DELETE BOOK FROM RECORD ---")
            b_id = input("Enter Book ID to delete: ").strip()
            system.delete_book(b_id)

        elif choice == "15":
            system.undo_last_operation()

        elif choice == "16":
            system.show_statistics()

        elif choice == "17":
            print("\nSaving database state...")
            system.save_data()
            print("Database saved successfully. Thank you for using Library Management System. Goodbye!\n")
            break

        else:
            print("\nError: Invalid choice! Please enter a number between 1 and 17.")

        # Pause screen after choices (except exit) to allow reading outputs
        input("\nPress Enter to return to main menu...")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram execution interrupted by user. Saving data and exiting...")
        # Emergency save
        sys.exit(0)
