Contact Book (Python | JSON Based)
Overview

This is a menu-driven Contact Book application built using Python.
It allows users to add, view, search, and delete contacts, with all data stored persistently in a JSON file.

The project focuses on:

File handling

JSON data management

Menu-based program flow

Safe CRUD operations

This is a command-line (CLI) application.

Features

Add new contacts

View all saved contacts

Search contacts by name (case-insensitive, partial match)

Delete contacts with confirmation

Persistent storage using JSON

Error handling for missing or corrupted files

Simple and clean menu workflow

Project Structure


├── contact_book.py     # Main application file
├── contacts.json       # Stores contact data
└── README.md           # Project documentation

Data Storage Format

All contacts are stored in contacts.json using the following structure:

[
    {
        "name": "John Doe",
        "phone": "9876543210",
        "email": "john@example.com"
    }
]


Important:

The file must start as an empty list: []

Do not manually add empty objects {}

How to Run

Make sure Python 3 is installed.

Clone or download this repository.

Ensure contacts.json exists and contains:

[]


Run the program:

python contact_book.py

Menu Options

When the program runs, you will see:

Add Contact

View Contacts

Search Contact

Delete Contact

Exit

Select an option by entering the corresponding number.

Validation & Safety

Duplicate phone numbers are not allowed.

Deletion requires user confirmation.

Invalid menu inputs are handled safely.

Program does not crash if the data file is missing or corrupted.

Concepts Used

Python functions

File handling

JSON serialization and deserialization

Lists and dictionaries

Loops and conditionals

Exception handling

Menu-driven program design

Possible Improvements

Update contact feature

Search by phone number

Convert to object-oriented design

Password protection

GUI or web version

Automatic backup of data file

Author

Built by Aryan Sonsurkar
First-year Computer Engineering student
Focused on learning through real projects.