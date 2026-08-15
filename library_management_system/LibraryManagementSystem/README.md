# Library Management System Using Data Structures and Algorithms in Python

## Introduction
The **Library Management System** is a console-based software application written in Python 3. It is designed specifically for college academic submissions to demonstrate the practical application of core **Data Structures and Algorithms (DSA)** in a real-world scenario. 

Rather than relying on modern high-level libraries or ORMs, this system implements core computer science concepts from scratch, including custom node-based linked lists, LIFO stacks, FIFO queues, and divide-and-conquer sorting.

---

## Features
- **Book Management**: Add new books, delete available books, search book database, and display books in a formatted table.
- **Member Management**: Register library members, search registered members, delete members, and display members database.
- **Issue & Return Transactions**: Borrow available books, check borrow status, return books, and automatically transfer returned books to waiting users.
- **Waiting Queue**: FIFO waiting lists for books that are currently checked out.
- **Transaction Rollback (Undo)**: Revert the last issue or return operation using a transaction stack.
- **Library Statistics**: Real-time dashboard calculating total counts, checkouts, and waiting lists dynamically.
- **Data Persistence**: JSON-based file storage that saves state automatically on changes and exits, with error handling for corrupted files.

---

## DSA Concepts Implemented

1. **Dynamic Array / List**: Python's native `list` is utilized to hold the dynamic collection of books, allowing efficient index-based access.
2. **Singly Linked List**: A custom, pointer-based linked list (`MemberLinkedList`) is built using a custom `MemberNode` class to store and manage members.
3. **Stack (LIFO)**: A custom, node-based LIFO stack (`UndoStack`) is implemented to track transaction history (issue/return) and support multi-level undo operations.
4. **Queue (FIFO)**: A custom, node-based FIFO queue (`WaitingQueue`) is assigned to each book to manage waiting members in a first-come, first-served order.
5. **Hash Table**: A Python dictionary (`book_hash`) maps `book_id -> Book` to achieve average $O(1)$ search performance for ID lookups.
6. **Merge Sort**: A custom recursive Merge Sort algorithm sorts books alphabetically by Title or Author with $O(N \log N)$ time complexity.
7. **Linear Search**: Used for partial title-matching searches with $O(N)$ complexity.

---

## Technologies Used
- **Language**: Python 3.7+
- **Standard Library**:
  - `os`: Cross-platform screen-clearing and path resolution.
  - `json`: Data serialization and persistence.
  - `sys`: Console stream reconfiguration (UTF-8 console output).

---

## Project Structure
```text
LibraryManagementSystem/
│
├── library_management.py   # Main executable Python program
├── library_data.json       # JSON file for persistent database storage
├── README.md               # User manual & project overview (this file)
├── requirements.txt        # Package requirements (Python standard library only)
└── PROJECT_REPORT.md       # Comprehensive academic submission report
```

---

## Installation & How to Run

### Prerequisites
- Python 3.7 or higher installed on your computer.

### Step 1: Clone or Copy the Folder
Ensure that the `LibraryManagementSystem` folder contains the files listed in the structure above.

### Step 2: Open Terminal / Command Prompt
Navigate to the directory containing `library_management.py`:
```bash
cd LibraryManagementSystem
```

### Step 3: Run the Application
Start the program using python:
```bash
python library_management.py
```

*Note: On Windows, the program automatically reconfigures the console output stream to UTF-8, enabling clean box-drawing Unicode characters on modern terminals.*

---

## Time & Space Complexity

| Data Structure / Operation | Underlying Algorithm | Time Complexity | Space Complexity |
|----------------------------|----------------------|-----------------|------------------|
| **Book ID Search**         | Hash Table Lookup    | $O(1)$ Average  | $O(1)$           |
| **Book Title Search**       | Linear Search        | $O(N)$          | $O(1)$           |
| **Book Sorting**           | Merge Sort           | $O(N \log N)$   | $O(N)$           |
| **Member Addition**        | Linked List Insert   | $O(N)$          | $O(1)$           |
| **Member Deletion**        | Linked List Delete   | $O(N)$          | $O(1)$           |
| **Undo Transaction**       | Stack Pop            | $O(1)$          | $O(1)$           |
| **Waiting Queue Join**     | Queue Enqueue        | $O(1)$          | $O(1)$           |
| **Waiting Queue Process**  | Queue Dequeue        | $O(1)$          | $O(1)$           |

---

## Sample Command Line Output

### Main Menu Interface
```text
========================================================
             LIBRARY MANAGEMENT SYSTEM
========================================================
1. Add Book
2. Display All Books
3. Search Book by ID
4. Search Book by Title
5. Sort Books by Title
6. Sort Books by Author
7. Add Member
8. Display Members
9. Search Member
10. Issue Book
11. Return Book
12. View Issued Books
13. View Waiting Queue
14. Delete Book
15. Undo Last Operation
16. Library Statistics
17. Exit
========================================================
Enter your choice (1-17): 
```

### Books Database Display (Choice 2)
```text
┌──────────┬─────────────────────────┬──────────────────────┬────────────┬────────────┐
│ Book ID  │ Title                   │ Author               │ Status     │ Issued To  │
├──────────┼─────────────────────────┼──────────────────────┼────────────┼────────────┤
│ B101     │ Python Programming      │ Guido van Rossum     │ Available  │ -          │
│ B102     │ Data Structures         │ Mark Allen Weiss     │ Available  │ -          │
│ B103     │ Artificial Intelligence │ Stuart Russell       │ Available  │ -          │
│ B104     │ Database Management     │ Abraham Silberschatz │ Available  │ -          │
│ B105     │ Machine Learning        │ Tom Mitchell         │ Available  │ -          │
└──────────┴─────────────────────────┴──────────────────────┴────────────┴────────────┘
```

---

## Future Enhancements
- **Graphical User Interface (GUI)**: Migrate from CLI to a web interface or Tkinter.
- **Detailed Log Audits**: Track member transaction histories over longer durations.
- **Fine / Late Fee Calculator**: Add automated fee calculations based on due dates.
- **Database Backend**: Port storage from flat JSON files to SQLite or PostgreSQL.
  
## Project Report
[View Project Report](Library_Management_System_Project_Report.pdf)



[View Project Report](Library_Management_System_Project_Report.pdf)
