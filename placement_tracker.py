# Placement Preparation Tracker
# Python + SQLite beginner-friendly project

import sqlite3

# 1️⃣ Database connect karna
conn = sqlite3.connect("placement.db")  # database file create hogi agar nahi hai
cursor = conn.cursor()
print("Database connected successfully!")

# 2️⃣ Table create karna
cursor.execute("""
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT,
    role TEXT,
    status TEXT,
    apply_date TEXT
)
""")
conn.commit()
print("Table created successfully!")

# 3️⃣ Function to add a new application
def add_application():
    company = input("Enter company name: ")
    role = input("Enter job role: ")
    status = input("Enter status (Applied/Shortlisted/Rejected): ")
    date = input("Enter apply date (YYYY-MM-DD): ")

    cursor.execute("""
        INSERT INTO applications (company_name, role, status, apply_date)
        VALUES (?, ?, ?, ?)
    """, (company, role, status, date))

    conn.commit()
    print("Application added successfully!")

# 4️⃣ Function to view all applications
def view_applications():
    cursor.execute("SELECT * FROM applications")
    rows = cursor.fetchall()

    if not rows:
        print("No applications found.")
    else:
        print("\n--- All Applications ---")
        for row in rows:
            print(f"ID: {row[0]}, Company: {row[1]}, Role: {row[2]}, Status: {row[3]}, Date: {row[4]}")

# 5️⃣ Main Menu (loop for multiple applications)
while True:
    print("\n--- Placement Preparation Tracker ---")
    print("1. Add Application")
    print("2. View Applications")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_application()
    elif choice == "2":
        view_applications()
    elif choice == "3":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")

# 6️⃣ Connection close karna
conn.close()
print("Database connection closed.")
