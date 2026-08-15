# Academic Project Report
## Subject: Data Structures and Algorithms (DSA) Lab Project
## Title: Library Management System Using Data Structures and Algorithms in Python

---

## 1. Introduction
The **Library Management System Using Data Structures and Algorithms in Python** is a command-line software application developed to manage library records, member subscriptions, books issuing, returns, and waiting lists. 

As part of the B.Tech Artificial Intelligence and Data Science curriculum, this project focuses on implementing foundational computer science data structures and algorithms from scratch. Rather than abstracting storage and search functions behind high-level framework wrappers, this system relies on pointer-manipulation and fundamental structures (Singly Linked Lists, Stacks, Queues, Hash Tables) to solve common database constraints like search latency, execution complexity, transaction rollback, and prioritized resource allocation.

---

## 2. Problem Statement
Manual library record-keeping is prone to high search latencies, data redundancy, and error-prone tracking of borrows. While standard enterprise software handles these operations using commercial relational databases, these solutions obscure the underlying performance mechanics. 

For students of computer science, the challenge is to write a lightweight, local system that handles:
1. Fast constant-time book lookups by unique identifier.
2. Dynamic member registration using nodes to optimize memory footprint.
3. Multi-level transaction rollback ("Undo") to revert mistakes.
4. First-Come, First-Served (FIFO) wait-listing for heavily demanded books.
5. In-memory sorting of records for clean categorization.

---

## 3. Objectives
The core objectives of this project are:
- To design and implement a **Singly Linked List** using references (pointers) to record member directories dynamically.
- To implement a **Stack** (LIFO) to track library transactions (Issue/Return) and enable rolling back mistakes.
- To implement a **Queue** (FIFO) to structure a fair waiting queue for unavailable books.
- To build a custom **Hash Map** lookup model to access book records in $O(1)$ average time.
- To write a custom **Merge Sort** algorithm to demonstrate $O(N \log N)$ sorting complexities.
- To build a file persistence engine using JSON to store and reload library configurations.

---

## 4. Existing System
Traditional beginner programming solutions rely heavily on flat arrays (Python lists) for all database operations. 
### Drawbacks of the Existing Systems:
- **Search Latency**: Searching for books or members requires iterating through the entire list, resulting in $O(N)$ lookup times. As data sizes scale, execution speeds drop linearly.
- **Resource waste**: Flat arrays have static memory layouts. Inserting or deleting records from the middle of the arrays leads to expensive element-shifting overhead.
- **No Mistake Redo/Undo**: Basic systems lack transactional history, requiring manual re-entry if an issue/return operation is logged incorrectly.
- **Unorganized Queue Management**: Waiting lists are either omitted or handled through static lists, failing to model real-world First-Come, First-Served queue behaviors.

---

## 5. Proposed System
The proposed system addresses the limitations of basic models by introducing customized, pointer-based data structures:
- **Custom Linked Lists** eliminate the memory-shifting overhead of traditional array deletions.
- **Hash Table Dictionaries** optimize Book ID searches, changing search complexities from $O(N)$ linear scans to $O(1)$ constant-time lookups.
- **Custom Transaction Stack** records and reverts borrow/return actions.
- **Custom Waiting Queues** map individual FIFO buffers to each issued book.
- **Merge Sort** delivers a guaranteed $O(N \log N)$ runtime sorting efficiency for title and author displays.

---

## 6. Scope of the Project
This project serves as a standalone desktop utility suitable for small-scale operations (department libraries, school labs, personal book collections). Structurally, it forms a foundation for understanding transaction logs, index tables, and linked allocation. It is highly optimized for educational demonstrations, project vivas, and B.Tech lab examinations.

---

## 7. Technologies Used
- **Core Language**: Python 3.x
- **Development Environment**: VS Code / Antigravity IDE
- **Data Format**: JSON (JavaScript Object Notation) for flat-file database storage.
- **System Modules**: `os` (screen refresh), `json` (file parsing), `sys` (UTF-8 terminal encoding configuration).
- **Libraries**: Only Python standard libraries are used to keep the system lightweight and free of external package dependencies.

---

## 8. Data Structures Used

### A. Dynamic Array (List)
Used to maintain the primary collection of books. It provides $O(1)$ amortized insertion at the end of the collection and quick iteration for rendering records.
```python
self.books = []  # Holds Book objects
```

### B. Singly Linked List
Implemented from scratch using `MemberNode` structures. It stores registered library members. This demonstrates pointer assignments (`node.next`) and linear list traversals.
```text
Head -> [M001 | Akshaya] -> [M002 | Priya] -> [M003 | Rahul] -> NULL
```

### C. Stack
A LIFO (Last-In-First-Out) pointer stack (`UndoStack`) is used to store issue and return operations. Rolling back an operation pops the top of the stack and reverses its state change.
```text
[TOP] -> [Return Book B101] -> [Issue Book B102] -> NULL
```

### D. Queue
A node-based FIFO (First-In-First-Out) queue (`WaitingQueue`) is created for each book. Borrowers who request an unavailable book are placed at the rear of the queue (`enqueue`). When the book is returned, the front member is dequeued (`dequeue`) and assigned the book.
```text
[FRONT] -> Member M002 -> Member M003 -> [REAR]
```

### E. Hash Table
A Python dictionary (`book_hash`) is mapped to the books collection. This maps the string `book_id` to its corresponding memory address, providing $O(1)$ average time complexity for lookups.
```python
self.book_hash = { "b101": book_obj_1, "b102": book_obj_2 }
```

---

## 9. Algorithms Used

### A. Searching
1. **Hash-Based Lookup**: Locates books by unique IDs in $O(1)$ time by querying the `book_hash` map.
2. **Linear Search**: Scans the dynamic array of books linearly to locate matching titles. Allows partial character matching (e.g., searching for "python" matches "Python Programming" and "Advanced Python"). Time complexity: $O(N)$.

### B. Sorting (Merge Sort)
A recursive, divide-and-conquer sorting algorithm. It splits the books array in halves, recursively sorts them, and merges the sorted sublists.
- **Time Complexity**: $O(N \log N)$ in best, average, and worst cases.
- **Space Complexity**: $O(N)$ auxiliary space.

### C. Operations
1. **Insert (Add Book/Member)**: Adds a book to the list and hash map. Appends a member to the end of the custom linked list.
2. **Delete (Remove Book/Member)**: Deletes a book from the list and hash map if it is not currently issued. Deletes a member node by restructuring pointers in the linked list.
3. **Issue Book**: Verifies book availability. If available, it assigns the book and pushes the operation to the stack. If unavailable, it offers to queue the member.
4. **Return Book**: Clears borrow records. If a waiting list exists, it automatically issues the book to the next queued member.
5. **Undo (Rollback)**: Reverts the last transaction. If a return was auto-issued, it rolls back both the return and the auto-issue, restoring the waiting member to the front of the queue.

---

## 10. System Architecture

```text
  +--------------------------------------------------------------+
  |                   User Interface (CLI Menu)                  |
  +------------------------------+-------------------------------+
                                 | Input/Output
                                 v
  +--------------------------------------------------------------+
  |                     Library System Manager                   |
  +----+------------------+-----------------+--------------+-----+
       |                  |                 |              |
       v                  v                 v              v
+------++------+   +------++------+  +------++-----+  +----++----+
|  Book Hash   |   | Books Array  |  | Member LL   |  |Undo Stack|
| (Hash Table) |   |(Dynamic Array|  |(Linked List)|  | (Stack)  |
+--------------+   +--------------+  +-------------+  +----------+
       |                  |                 |              |
       +------------------+--------+--------+--------------+
                                   | Save/Load
                                   v
                    +--------------+--------------+
                    |      JSON File database     |
                    |     (library_data.json)     |
                    +-----------------------------+
```

---

## 11. Module Description

- **`Book`**: Entity class containing `book_id`, `title`, `author`, `is_available`, and `issued_to`.
- **`MemberNode` & `MemberLinkedList`**: Manages member records. Restricts duplicate IDs, traverses nodes, and handles record deletions.
- **`StackNode` & `UndoStack`**: Manages undo transactions. Implements `push`, `pop`, `peek`, and converts stack state to lists for storage.
- **`QueueNode` & `WaitingQueue`**: Manages waitlists. Implements `enqueue`, `dequeue`, `prepend` (restoring members to the front during undo), and checks for duplicates.
- **`LibrarySystem`**: The coordinator. Manages core operations (Issue, Return, Search, Sort, Stats), loading data, and saving data.

---

## 12. Algorithm / Pseudocode

### A. Algorithm for Merge Sort
```text
Algorithm MergeSort(A, key_func)
    if length(A) <= 1 then
        return A
    
    mid = length(A) / 2
    left_half = MergeSort(A[0 ... mid], key_func)
    right_half = MergeSort(A[mid ... end], key_func)
    
    return Merge(left_half, right_half, key_func)

Algorithm Merge(Left, Right, key_func)
    Result = empty list
    i = 0, j = 0
    while i < length(Left) and j < length(Right) do
        val_l = lowercase(key_func(Left[i]))
        val_r = lowercase(key_func(Right[j]))
        if val_l <= val_r then
            append Left[i] to Result
            i = i + 1
        else
            append Right[j] to Result
            j = j + 1
            
    append remaining elements of Left to Result
    append remaining elements of Right to Result
    return Result
```

### B. Algorithm for Book Issuing
```text
Algorithm IssueBook(book_id, member_id)
    if book_id not in book_hash then
        print "Book not found"
        return False
        
    member = search_member(member_id)
    if member is NULL then
        print "Member not found"
        return False
        
    book = book_hash[book_id]
    if book.is_available is True then
        book.is_available = False
        book.issued_to = member_id
        push to undo_stack ("issue", book_id, member_id)
        save_to_json()
        print "Issued successfully"
        return True
    else
        print "Book is unavailable"
        choice = get_user_input("Join waiting queue? (y/n)")
        if choice == 'y' then
            queue = waiting_queues[book_id]
            queue.enqueue(member_id)
            save_to_json()
            print "Added to waiting queue"
            return True
    return False
```

### C. Algorithm for Book Returning
```text
Algorithm ReturnBook(book_id)
    if book_id not in book_hash then
        print "Book not found"
        return False
        
    book = book_hash[book_id]
    if book.is_available is True then
        print "Book is not issued"
        return False
        
    original_member = book.issued_to
    queue = waiting_queues[book_id]
    auto_issued_to = NULL
    
    if queue exists and is not empty then
        next_member = queue.dequeue()
        book.issued_to = next_member
        auto_issued_to = next_member
        print "Auto-issued to waiting member"
    else
        book.is_available = True
        book.issued_to = NULL
        print "Book is now available"
        
    push to undo_stack ("return", book_id, original_member, auto_issued_to)
    save_to_json()
    return True
```

---

## 13. Flowchart

```text
                 START
                   |
                   v
         Load library_data.json
         (Create if not present)
                   |
                   v
             Display Menu
                   |
                   v
             Enter Choice (1-17)
                   |
       +-----------+-----------------------+---------------------+
       |                                   |                     |
       v                                   v                     v
 [1. Add Book]                      [10. Issue Book]      [11. Return Book]
       |                                   |                     |
Check Duplicate ID                  Check Book/Member     Check Issued Status
       |                                   |                     |
Add to Array & Hash                  Book Available?       Has Waiting Queue?
       |                            /               \      /                \
       |                           Yes              No   Yes                 No
       |                           /                 \   /                    \
       |                 Mark Issued    Prompt Queue  Auto-issue        Mark Available
       |                 Push to Stack   Enqueue      Push Return Stack  Push Return Stack
       |                       |              |            \                /
       +-----------------------+--------------+-------------+------+-------+
                                                            |
                                                            v
                                                        Save Data
                                                            |
                                                            v
                                                      Menu Loop or Exit
```

---

## 14. Time Complexity Analysis

The following table summarizes the data structures and complexity profiles implemented in this project:

| Data Structure / Operation | Application | Expected Complexity (Theoretical) | Actual Complexity (Implementation) |
|---|---|---|---|
| **List / Dynamic Array** | Storing Book records | $O(1)$ append, $O(N)$ search | $O(1)$ append, $O(N)$ linear title search |
| **Singly Linked List** | Storing Member records | $O(1)$ head insertion, $O(N)$ deletion | $O(N)$ tail insertion, $O(N)$ deletion |
| **Stack** | Undo operation rollback history | $O(1)$ push/pop | $O(1)$ push/pop (custom node-based stack) |
| **Queue** | Book waiting lists | $O(1)$ enqueue/dequeue | $O(1)$ enqueue/dequeue (custom node-based queue) |
| **Hash Table** | Book ID search | $O(1)$ average lookup | $O(1)$ average lookup (Python dictionary) |
| **Searching** | Linear title scan | $O(N)$ | $O(N)$ (case-insensitive substring filter) |
| **Sorting** | Displaying alphabetically | $O(N \log N)$ | $O(N \log N)$ (Merge Sort algorithm) |

---

## 15. Test Cases

| Test Case | Description | Input | Expected Output | Status |
|---|---|---|---|---|
| **TC-01** | Add Book with New ID | ID: B106, Title: Deep Learning, Author: Ian Goodfellow | Book added successfully message. | **Pass** |
| **TC-02** | Add Book with Duplicate ID | ID: B101, Title: Learning Python, Author: Mark Lutz | Error: A book with ID 'B101' already exists. | **Pass** |
| **TC-03** | Display Books | Select Option 2 | Formatted ASCII table containing all book items. | **Pass** |
| **TC-04** | Search Book by ID (Exist) | ID: B101 | Formatted single-row table showing B101 details. | **Pass** |
| **TC-05** | Search Book by ID (Missing)| ID: B999 | Result: Book ID 'B999' not found. | **Pass** |
| **TC-06** | Search Book by Title (Match) | Keyword: python | Prints match results for "Python Programming". | **Pass** |
| **TC-07** | Search Book by Title (Null) | Keyword: physics | Result: No books match the title query. | **Pass** |
| **TC-08** | Sort Books by Title | Select Option 5 | Prints list of books sorted alphabetically. | **Pass** |
| **TC-09** | Sort Books by Author | Select Option 6 | Prints list of books sorted by author. | **Pass** |
| **TC-10** | Add Member with New ID | ID: M004, Name: Ramesh | Member registered successfully message. | **Pass** |
| **TC-11** | Add Member with Duplicate ID | ID: M001, Name: Suresh | Error: Member ID 'M001' already exists. | **Pass** |
| **TC-12** | Issue Available Book | Book ID: B101, Member ID: M001 | Success: Book B101 issued to M001. | **Pass** |
| **TC-13** | Issue Issued Book (Queue) | Book ID: B101, Member ID: M002 | Prompt: Join waiting queue? Input 'y' -> Success. | **Pass** |
| **TC-14** | Return Book with Waiting Queue| Book ID: B101 | Returned successfully. Auto-issued to M002. | **Pass** |
| **TC-15** | Undo Return (Re-assign) | Select Option 15 | Undo successful: Re-assign to M001. Queue M002 restored. | **Pass** |
| **TC-16** | Delete Book (Issued) | Book ID: B101 (issued) | Error: Cannot delete an issued book. | **Pass** |
| **TC-17** | Delete Book (Available) | Book ID: B105 (available) | Success: Book B105 deleted. | **Pass** |
| **TC-18** | Persistence Validation | Exit and Restart | Program loads and displays state of previous execution. | **Pass** |

---

## 16. Sample Outputs

### Display Books Table
```text
┌──────────┬─────────────────────────┬──────────────────────┬────────────┬────────────┐
│ Book ID  │ Title                   │ Author               │ Status     │ Issued To  │
├──────────┼─────────────────────────┼──────────────────────┼────────────┼────────────┤
│ B101     │ Python Programming      │ Guido van Rossum     │ Available  │ -          │
│ B102     │ Data Structures         │ Mark Allen Weiss     │ Available  │ -          │
│ B103     │ Artificial Intelligence │ Stuart Russell       │ Available  │ -          │
└──────────┴─────────────────────────┴──────────────────────┴────────────┴────────────┘
```

### Issue Operations
```text
Enter Book ID: B101
Enter Member ID: M001
Success: Book 'Python Programming' (ID: B101) has been issued to 'Akshaya' (ID: M001).
```

### Return and Auto-Issue from Waiting Queue
```text
Enter Book ID to return: B101

Book 'Python Programming' returned successfully.
--> Book automatically issued to waiting member: 'Priya' (ID: M002)
```

---

## 17. Advantages
- **Optimal Lookups**: Using Hash Tables reduces lookup latencies from $O(N)$ to $O(1)$.
- **Flexible Memory**: Custom Member Singly Linked Lists allocate memory dynamically on the heap without shifting overhead.
- **Fair Allocation**: Node-based FIFO waiting queues ensure books are distributed fairly when demand exceeds availability.
- **Robust Error Handling**: Program maintains data stability by validating inputs and automatically recovering corrupted JSON databases.

---

## 18. Limitations
- **Console-based Interface**: Lacks a Graphical User Interface (GUI), which may feel less modern for non-technical users.
- **Local JSON File Size**: Flat JSON file persistence requires loading the entire dataset into memory. This is not suitable for enterprise systems with millions of records.
- **Single Instance**: Designed as a single-user system. It does not handle concurrent read/write locks or multi-threaded network request loops.

---

## 19. Future Enhancements
- **Multi-user Networking**: Develop a client-server socket backend allowing multiple librarians to access the system simultaneously.
- **Relational Database integration**: Replace JSON file storage with SQLite or PostgreSQL to handle large record volumes.
- **Bar-code Scanning**: Integrate barcode scanners to automate book entries during issues and returns.
- **Automatic Notification System**: Use email or SMS APIs to notify members when they reach the front of a book's waiting queue.

---

## 20. Conclusion
This project successfully demonstrates the use of custom data structures and algorithms in software engineering. By implementing standard computer science structures from scratch, the application maintains optimal execution efficiencies:
- Searching is accelerated using **Hash Tables**.
- Sorting is managed efficiently using **Merge Sort**.
- Queue buffers and undo tracking are handled using **FIFO Queues** and **LIFO Stacks**.

The system is fully functional, persistent, and robust against user errors, making it an excellent demonstration of DSA fundamentals for third-year engineering evaluations.

---

## 21. Viva Questions & Answers (DSA Focus)

### Q1. What is a Data Structure?
**Ans**: A data structure is a systematic way of organizing, managing, and storing data in computer memory so that operations can be performed efficiently.

### Q2. Why did you use a standard Python list for books?
**Ans**: A Python list is implemented internally as a dynamic array. It provides $O(1)$ amortized insertion at the end and index-based access, which works well for rendering formatted tables of books.

### Q3. Why did you use a custom linked list for storing library members instead of a Python list?
**Ans**: A custom Singly Linked List dynamically allocates memory for member nodes as they are registered. This prevents memory pre-allocation waste and avoids the element-shifting overhead associated with insertions and deletions in flat arrays.

### Q4. What is a Singly Linked List?
**Ans**: A Singly Linked List is a linear data structure where elements are stored in nodes. Each node contains a data field and a pointer (`next`) pointing to the next node in the sequence.

### Q5. What is a Stack data structure?
**Ans**: A stack is a linear data structure that follows the LIFO (Last-In-First-Out) principle. Elements are inserted (`push`) and removed (`pop`) from the same end, called the `top`.

### Q6. Why is a Stack suitable for the Undo operation in your project?
**Ans**: The Undo operation requires rolling back the most recent transaction first. A Stack's LIFO property naturally returns the last transaction at the top of the stack, making it ideal for tracking and reversing history.

### Q7. Explain the terms LIFO and FIFO.
**Ans**: 
- **LIFO (Last-In-First-Out)**: The element added last is the first to be removed (used in Stack).
- **FIFO (First-In-First-Out)**: The element added first is the first to be removed (used in Queue).

### Q8. What is a Queue data structure?
**Ans**: A Queue is a linear data structure that follows the FIFO principle. Elements are inserted at the back (`rear`) and removed from the front (`front`).

### Q9. Why is a Queue used for waiting members?
**Ans**: In libraries, waiting lists must be fair. A Queue ensures a First-Come, First-Served (FIFO) process, assigning returned books to members in the exact order they requested them.

### Q10. What is Hashing and how is it used in your project?
**Ans**: Hashing is the process of converting a key into a specific array index using a hash function. We use Python's built-in dictionary class (which is implemented as a Hash Table) to map `book_id -> Book` for $O(1)$ average search times.

### Q11. Why did you map a dictionary `book_hash` in addition to the books list?
**Ans**: If we only used a list, searching for a book by ID would require checking each book one by one, taking $O(N)$ time. The dictionary provides $O(1)$ constant-time lookups by mapping the book ID directly to its object.

### Q12. What is the average time complexity of searching a book by ID in your system?
**Ans**: The average time complexity is $O(1)$ constant time because the lookup queries the `book_hash` dictionary directly.

### Q13. How does Search by Title work, and what is its time complexity?
**Ans**: Search by Title performs a linear search over the books list. It checks if the search string is a substring of each book's title. Its time complexity is $O(N)$ where $N$ is the total number of books.

### Q14. Which sorting algorithm did you implement and why?
**Ans**: We implemented **Merge Sort**. Unlike Quick Sort, which can degrade to $O(N^2)$ in worst-case scenarios, Merge Sort guarantees a time complexity of $O(N \log N)$ in all cases, making it highly reliable.

### Q15. Explain how the Merge Sort algorithm works.
**Ans**: Merge Sort is a divide-and-conquer algorithm. It recursively splits the unsorted list into two halves until each sublist contains a single element. It then merges these sorted sublists back together to produce the final sorted list.

### Q16. What is the time complexity of your sorting algorithm?
**Ans**: The time complexity is $O(N \log N)$ for best, average, and worst cases.

### Q17. What is JSON and why did you use it for data persistence?
**Ans**: JSON (JavaScript Object Notation) is a lightweight, human-readable data exchange format. We use it to save our program's state to disk as a text file (`library_data.json`), ensuring records persist after the program exits.

### Q18. How does the system handle corrupted JSON data files?
**Ans**: The program catches parsing exceptions during load operations. If the JSON is invalid, it prompts the user to either reset the system to its default sample data (after creating a backup of the corrupted file) or exit the program to fix it manually.

### Q19. What happens when a book is issued, but it is already borrowed?
**Ans**: The system informs the user that the book is unavailable and asks if they want to join its waiting queue. If they agree, their Member ID is enqueued (`enqueue`) in that book's queue.

### Q20. How does automatic waiting-list allocation work in your code?
**Ans**: When a book is returned, the system checks if the book has a waiting queue. If the queue is not empty, it dequeues the first Member ID and automatically issues the book to that member, bypasses making it "Available".

### Q21. Explain how your system handles an Undo operation for a Return Book transaction.
**Ans**: A return transaction can trigger an automatic issue to a waiting member. If this return is undone, the stack pop triggers a two-step rollback: it un-issues the book from the waiting member, prepends (`prepend`) that member back to the front of the queue, and re-assigns the book to the original borrower.

### Q22. How do you prevent duplicate Book IDs during addition?
**Ans**: When adding a book, the program checks if the lowercase Book ID exists in the `book_hash` dictionary. If it does, the operation is blocked, and an error is displayed.

### Q23. Why is deleting a book restricted if the book is issued?
**Ans**: Deleting an issued book would leave the system in an inconsistent state, as a member would still be borrowing a book that no longer exists in the library records. The delete operation is blocked until the book is returned.

### Q24. What are the limitations of using a flat JSON file for storage?
**Ans**: JSON file persistence requires loading the entire dataset into RAM at once. While fine for small datasets, this approach does not scale well for large databases with millions of rows, where a relational database (like SQLite or PostgreSQL) would be more efficient.

### Q25. Why is this project classified as a DSA project rather than a basic application?
**Ans**: Rather than using high-level framework features to hide data manipulation, this project builds and manages pointers, node connections, and memory lookups directly. The custom implementations of singly linked lists, stacks, queues, and merge sort demonstrate a clear understanding of runtime complexity ($O$) and space efficiency in software design.
