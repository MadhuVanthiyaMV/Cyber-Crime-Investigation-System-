import sqlite3

# Connect to the database
conn = sqlite3.connect("cybercrime.db")

# Create a cursor
cursor = conn.cursor()

# Create the complaints table
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    mobile TEXT,
    email TEXT,
    aadhaar TEXT,
    date TEXT,
    complaint_type TEXT,           
    amount TEXT,
    description TEXT,
    status TEXT
    investigation_notes TEXT           
)
""")

# Save changes
conn.commit()

# Close the connection
conn.close()

print("Database Created Successfully")