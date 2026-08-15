#!/usr/bin/env python3
"""Streamlit Dashboard for Library Management System (DSA based)

Provides a visual, interactive UI over the existing backend implementation in
`library_management.py`. All data operations are delegated to the existing
`LibrarySystem` class; no DSA logic is duplicated.
"""

import streamlit as st
import plotly.express as px
from typing import List, Tuple

# Import backend classes
from library_management import LibrarySystem, WaitingQueue

# Initialise the library system (singleton for the app)
lib = LibrarySystem()
lib.load_data()

# ---------------------------------------------------------------------
# Helper functions to extract data for visualisation / tables
# ---------------------------------------------------------------------

def get_book_stats() -> Tuple[int, int, int]:
    total = len(lib.books)
    available = sum(1 for b in lib.books if b.is_available)
    issued = total - available
    return total, available, issued

def get_member_count() -> int:
    return len(lib.members.display_members())

def get_waiting_queue_count() -> int:
    return sum(q.size() for q in lib.waiting_queues.values())

def books_df():
    return [
        {
            "Book ID": b.book_id,
            "Title": b.title,
            "Author": b.author,
            "Status": "Available" if b.is_available else "Issued",
            "Issued To": b.issued_to or "-",
        }
        for b in lib.books
    ]

def members_df():
    members = lib.members.display_members()
    return [{"Member ID": m_id, "Name": name} for m_id, name in members]

def waiting_queue_df():
    rows = []
    for b_id, q in lib.waiting_queues.items():
        if q.is_empty():
            continue
        pos = 1
        node = q.front
        while node:
            rows.append({
                "Book ID": b_id.upper(),
                "Queue Position": pos,
                "Member ID": node.member_id,
                "Member Name": lib.members.search_member(node.member_id).name
                if lib.members.search_member(node.member_id)
                else "Unknown",
            })
            node = node.next
            pos += 1
    return rows

# ---------------------------------------------------------------------
# Page definitions
# ---------------------------------------------------------------------

def show_dashboard():
    st.title("📚 Library Management System")
    st.subheader("DSA‑Based Library Management System using Python")

    total, available, issued = get_book_stats()
    members = get_member_count()
    waiting = get_waiting_queue_count()

    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Total Books", total)
    col2.metric("Available Books", available)
    col3.metric("Issued Books", issued)
    col4.metric("Total Members", members)
    col5.metric("Waiting Queue", waiting)

    st.markdown("---")
    # Charts
    fig1 = px.pie(
        names=["Available", "Issued"],
        values=[available, issued],
        title="Books Availability",
        hole=0.4,
        color_discrete_sequence=["#4e79a7", "#e15759"],
    )
    st.plotly_chart(fig1, width='stretch')

    # Books by Author
    author_counts = {}
    for b in lib.books:
        author_counts[b.author] = author_counts.get(b.author, 0) + 1
    if author_counts:
        fig2 = px.bar(
            x=list(author_counts.keys()),
            y=list(author_counts.values()),
            title="Books per Author",
            labels={"x": "Author", "y": "Number of Books"},
            color_discrete_sequence=["#4e79a7"],
        )
    st.plotly_chart(fig2, width='stretch')

    # Books by Title (if manageable number)
    if total <= 15:
        fig3 = px.bar(
            x=[b.title for b in lib.books],
            y=[1] * total,
            title="Book Titles",
            labels={"x": "Title", "y": "Count"},
            color_discrete_sequence=["#4e79a7"],
        )
        st.plotly_chart(fig3, use_container_width=True)

def show_books():
    st.header("📖 Books Management")
    # Add Book
    with st.expander("Add New Book"):
        with st.form(key="add_book"):
            book_id = st.text_input("Book ID (e.g., B106)")
            title = st.text_input("Title")
            author = st.text_input("Author")
            submitted = st.form_submit_button("Add Book")
            if submitted:
                if lib.add_book(book_id, title, author):
                    st.success(f"Book '{title}' added.")
                else:
                    st.error("Failed to add book. Check for duplicate ID or empty fields.")

    # Delete Book
    with st.expander("Delete Book"):
        with st.form(key="del_book"):
            del_id = st.text_input("Book ID to delete")
            del_sub = st.form_submit_button("Delete")
            if del_sub:
                if lib.delete_book(del_id):
                    st.success(f"Book {del_id} deleted.")
                else:
                    st.error("Delete failed. Ensure ID exists and book is not issued.")

    # Search Book
    with st.expander("Search Book"):
        search_choice = st.radio("Search By", ["ID", "Title"], index=0)
        if search_choice == "ID":
            search_id = st.text_input("Enter Book ID")
            if st.button("Search"):
                book = lib.book_hash.get(search_id.lower())
                if book:
                    st.json({
                        "Book ID": book.book_id,
                        "Title": book.title,
                        "Author": book.author,
                        "Status": "Available" if book.is_available else "Issued",
                        "Issued To": book.issued_to or "-",
                    })
                else:
                    st.error("Book not found.")
        else:
            title_query = st.text_input("Enter part of Title")
            if st.button("Search"):
                matches = [b for b in lib.books if title_query.lower() in b.title.lower()]
                if matches:
                    st.table([
                        {
                            "Book ID": b.book_id,
                            "Title": b.title,
                            "Author": b.author,
                            "Status": "Available" if b.is_available else "Issued",
                        }
                        for b in matches
                    ])
                else:
                    st.info("No books match the query.")

    # Sort Books
    with st.expander("Sort Books"):
        sort_opt = st.selectbox("Sort By", ["Title", "Author"])
        if st.button("Sort"):
            if sort_opt == "Title":
                sorted_books = sorted(lib.books, key=lambda b: b.title.lower())
            else:
                sorted_books = sorted(lib.books, key=lambda b: b.author.lower())
            st.table([
                {
                    "Book ID": b.book_id,
                    "Title": b.title,
                    "Author": b.author,
                    "Status": "Available" if b.is_available else "Issued",
                }
                for b in sorted_books
            ])

    if st.button("Refresh Book List"):
        st.table(books_df())

def show_members():
    st.header("👥 Members Management")
    # Add Member
    with st.expander("Add Member"):
        with st.form(key="add_member"):
            mem_id = st.text_input("Member ID (e.g., M004)")
            name = st.text_input("Member Name")
            sub = st.form_submit_button("Add")
            if sub:
                if lib.add_member(mem_id, name):
                    st.success("Member added.")
                else:
                    st.error("Failed – duplicate ID or empty fields.")

    # Delete Member
    with st.expander("Delete Member"):
        del_id = st.text_input("Member ID to delete")
        if st.button("Delete"):
            if lib.members.delete_member(del_id):
                lib.save_data()
                st.success("Member deleted.")
            else:
                st.error("Member not found.")

    # Search Member
    with st.expander("Search Member"):
        search_id = st.text_input("Enter Member ID")
        if st.button("Search"):
            node = lib.members.search_member(search_id)
            if node:
                st.json({"Member ID": node.member_id, "Name": node.name})
            else:
                st.error("Member not found.")

    if st.button("Refresh Member List"):
        st.table(members_df())

def show_issue_return():
    st.header("🚀 Issue / Return Books")
    # Issue
    with st.expander("Issue Book"):
        with st.form(key="issue_form"):
            b_id = st.text_input("Book ID")
            m_id = st.text_input("Member ID")
            sub = st.form_submit_button("Issue")
            if sub:
                result = lib.issue_book(b_id, m_id)
                if result:
                    st.success("Book issued.")
                else:
                    # If issue failed because book unavailable, add to waiting queue manually
                    book_key = b_id.lower()
                    if book_key in lib.book_hash and not lib.book_hash[book_key].is_available:
                        q = lib.waiting_queues.setdefault(book_key, WaitingQueue())
                        if not q.contains(m_id):
                            q.enqueue(m_id)
                            lib.save_data()
                            st.info("Book unavailable – member added to waiting queue.")
                        else:
                            st.warning("Member already in waiting queue.")
                    else:
                        st.error("Issue failed – check IDs.")

    # Return
    with st.expander("Return Book"):
        with st.form(key="return_form"):
            ret_id = st.text_input("Book ID to Return")
            sub = st.form_submit_button("Return")
            if sub:
                if lib.return_book(ret_id):
                    st.success("Book returned (auto‑queue processing handled).")
                else:
                    st.error("Return failed – check Book ID.")

def show_waiting_queue():
    st.header("⏳ Waiting Queues")
    if not lib.waiting_queues:
        st.info("No active waiting queues.")
        return
    df = waiting_queue_df()
    if df:
        st.table(df)
    else:
        st.info("All queues are empty.")

def show_undo():
    st.header("↩️ Undo Last Operation")
    if st.button("Undo"):
        if lib.undo_last_operation():
            st.success("Undo successful.")
        else:
            st.error("Nothing to undo.")
    recent = lib.undo_stack.to_list()[:5]
    if recent:
        st.subheader("Recent Operations (most recent first)")
        st.json(recent)

def show_dsa_viz():
    st.header("🧩 DSA Visualisation")
    st.subheader("Books List (Dynamic Array)")
    st.table(books_df())

    st.subheader("Members (Singly Linked List)")
    nodes = []
    curr = lib.members.head
    while curr:
        nodes.append(f"{curr.member_id} ({curr.name})")
        curr = curr.next
    linked_repr = " → ".join(nodes) + " → None"
    st.code(linked_repr, language="text")

    st.subheader("Undo Stack (LIFO)")
    stack_list = lib.undo_stack.to_list()
    if stack_list:
        stack_repr = "\n".join([f"Top: {item}" for item in stack_list])
        st.code(stack_repr, language="text")
    else:
        st.info("Stack is empty.")

    st.subheader("Waiting Queues (FIFO)")
    for b_id, q in lib.waiting_queues.items():
        if q.is_empty():
            continue
        elems = []
        node = q.front
        while node:
            elems.append(node.member_id)
            node = node.next
        queue_repr = " → ".join(elems) + " → None"
        st.caption(f"Book {b_id.upper()} Queue:")
        st.code(queue_repr, language="text")

    st.subheader("Hash Table (Book ID → Book)")
    ht = {b.book_id: f"{b.title} by {b.author}" for b in lib.books}
    st.json(ht)

def show_statistics():
    st.header("📊 Library Statistics")
    total, available, issued = get_book_stats()
    members = get_member_count()
    waiting = get_waiting_queue_count()
    col1, col2, col3, col4, col5 = st.columns(5)
    col1.metric("Total Books", total)
    col2.metric("Available Books", available)
    col3.metric("Issued Books", issued)
    col4.metric("Total Members", members)
    col5.metric("Waiting Queue", waiting)
    # Re‑use dashboard charts for visual consistency
    show_dashboard()

def show_about():
    st.header("ℹ️ About this Project")
    st.markdown(
        """
        **Library Management System Using Data Structures and Algorithms in Python**
        
        * Demonstrates core DSA concepts (list, linked list, stack, queue, hash table).
        * Console version works via `python library_management.py`.
        * Streamlit dashboard provides a modern UI for live demonstration.
        * Data persistence is handled by `library_data.json` – both interfaces read/write the same file.
        """
    )
    st.markdown("---")
    st.markdown("*Screenshots will be added after the dashboard is running.*")

# ---------------------------------------------------------------------
# Streamlit App Layout
# ---------------------------------------------------------------------
st.set_page_config(page_title="Library Management Dashboard", layout="wide")
# Simple blue‑white colour scheme
st.markdown(
    """
    <style>
    .stApp { background-color: #f8f9fa; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sidebar navigation
page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Books",
        "Members",
        "Issue / Return",
        "Waiting Queue",
        "Undo",
        "DSA Visualization",
        "Statistics",
        "About Project",
    ],
)

if page == "Dashboard":
    show_dashboard()
elif page == "Books":
    show_books()
elif page == "Members":
    show_members()
elif page == "Issue / Return":
    show_issue_return()
elif page == "Waiting Queue":
    show_waiting_queue()
elif page == "Undo":
    show_undo()
elif page == "DSA Visualization":
    show_dsa_viz()
elif page == "Statistics":
    show_statistics()
elif page == "About Project":
    show_about()
