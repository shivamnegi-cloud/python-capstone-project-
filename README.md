# python-capstone-project-
📚 Library Management System with CSV Storage

📌 Project Overview

The Library Management System is a menu-driven Python application developed as a Capstone Project for Programming for Problem Solving Using Python (CSE 101).

It helps manage library book records, search books, issue books to students, process returns, and maintain inventory using CSV file storage.

🎯 Objectives

- Automate library book record management.
- Store book details using CSV files.
- Search books by ID or title.
- Issue and return books efficiently.
- Prevent duplicate book IDs.
- Display real-time library inventory summaries.

✨ Features

1. Display All Books – View all available and issued books.
2. Add New Book – Add books with unique IDs.
3. Search Books – Search by Book ID or title.
4. Issue Book – Issue available books to students.
5. Return Book – Update book status after return.
6. Delete Book – Delete records of available books.
7. Library Summary – View total, available, and issued books.
8. Exit – Close the application.

🛠️ Technologies Used

- Python 3
- CSV Module
- OS Module
- Visual Studio Code
- Git and GitHub

📂 Project Structure

Library-Management-System/
│
├── main.py
├── books.csv
└── README.md

⚙️ Requirements

- Python 3.6 or above
- VS Code or any Python-supported IDE
- Terminal or Command Prompt

No external Python libraries are required.

🚀 How to Run the Project

Step 1: Clone the repository.

git clone YOUR_GITHUB_REPOSITORY_LINK

Step 2: Open the project folder.

cd Library-Management-System

Step 3: Run the Python application.

python main.py

💾 Data Storage

The project uses "books.csv" to store book information permanently.

The CSV file contains the following fields:

- Book ID
- Title
- Author
- Category
- Status
- Issued To

The system initially contains 50 book records across 14 subject categories.

🧪 Testing

The application was tested using 18 functional and boundary test cases.

All 18 test cases passed, covering:

- File initialization
- Duplicate book prevention
- Book searching
- Issue and return operations
- Safe deletion
- Invalid menu inputs

👥 Team Members

- Ashwin Baghel
- Ishaan Rooprai
- Praveen K C
- Shivam
- Joel George

🎓 Academic Information

Course: Programming for Problem Solving Using Python (CSE 101)
Degree: B.Tech Computer Science and Engineering
University: K.R. Mangalam University
Supervisor: Dr. Ravinder Beniwal

🔮 Future Scope

- Graphical User Interface (GUI)
- Database integration using MySQL
- Student login and authentication
- Automated due-date reminders
- Fine calculation system

📜 License

This project is developed for academic and educational purposes.