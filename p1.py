import mysql.connector

# DB Connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="tiger",
    database="bookmyshow"
)

cursor = conn.cursor()

# ---------------- REGISTER ----------------
def register():
    name = input("Enter username: ")
    password = input("Enter password: ")

    query = "INSERT INTO users(name, password) VALUES(%s, %s)"
    values = (name, password)

    cursor.execute(query, values)
    conn.commit()

    print("✅ Registration Successful")

# ---------------- LOGIN ----------------
def login():
    name = input("Enter username: ")
    password = input("Enter password: ")

    query = "SELECT * FROM users WHERE name=%s AND password=%s"
    values = (name, password)

    cursor.execute(query, values)
    result = cursor.fetchone()

    if result:
        print("✅ Login Successful")
        return True
    else:
        print("❌ Invalid Credentials")
        return False

# ---------------- VIEW MOVIES ----------------
def view_movies():
    cursor.execute("SELECT * FROM movies")
    movies = cursor.fetchall()

    print("\n🎬 Available Movies:")
    for m in movies:
        print(f"ID: {m[0]} | Name: {m[1]} | Seats: {m[2]}")

# ---------------- BOOK TICKET ----------------
def book_ticket():
    view_movies()

    movie_id = int(input("Enter Movie ID: "))
    tickets = int(input("Enter number of tickets: "))

    # Check available seats
    query = "SELECT seats FROM movies WHERE movie_id=%s"
    cursor.execute(query, (movie_id,))
    result = cursor.fetchone()

    if result:
        available_seats = result[0]

        if tickets <= available_seats:
            new_seats = available_seats - tickets

            update_query = "UPDATE movies SET seats=%s WHERE movie_id=%s"
            cursor.execute(update_query, (new_seats, movie_id))
            conn.commit()

            print("🎉 Ticket Booked Successfully!")
        else:
            print("❌ Not enough seats available")
    else:
        print("❌ Invalid Movie ID")

# ---------------- MAIN MENU ----------------
while True:
    print("\n===== BOOK MY SHOW =====")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        register()

    elif choice == 2:
        if login():
            while True:
                print("\n---- USER MENU ----")
                print("1. View Movies")
                print("2. Book Ticket")
                print("3. Logout")

                user_choice = int(input("Enter choice: "))

                if user_choice == 1:
                    view_movies()
                elif user_choice == 2:
                    book_ticket()
                elif user_choice == 3:
                    print("Logged out")
                    break
                else:
                    print("Invalid choice")

    elif choice == 3:
        print("Thank you!")
        break

    else:
        print("Invalid choice")