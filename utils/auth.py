import csv
import os

FILE = "data/users.csv"

# Create file if not exists
def init_user_file():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["username", "password"])


# REGISTER FUNCTION
def register():
    init_user_file()

    username = input("Enter username: ")
    password = input("Enter password: ")

    # Check if user already exists
    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if row[0] == username:
                print("❌ Username already exists!")
                return

    # Save new user
    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([username, password])

    print("✅ Registered successfully!")


# LOGIN FUNCTION
def login():
    init_user_file()

    username = input("Username: ")
    password = input("Password: ")

    with open(FILE, "r") as f:
        reader = csv.reader(f)
        next(reader)

        for row in reader:
            if row[0] == username and row[1] == password:
                print("✅ Login successful!")
                return True

    print("❌ Invalid credentials")
    return False