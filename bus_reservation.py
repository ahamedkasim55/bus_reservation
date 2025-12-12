import mysql.connector

# ----------------------------
# DATABASE CONNECTION
# ----------------------------
def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",        # keep empty unless you set one
        database="bus_reservation"
    )
    return conn


# ----------------------------
# ADD ROUTE
# ----------------------------
def add_route(start_point, end_point, price_per_seat, total_seats):
    conn = get_connection()
    cur = conn.cursor()

    sql = """
    INSERT INTO routes (start_point, end_point, price_per_seat, total_seats, available_seats)
    VALUES (%s, %s, %s, %s, %s)
    """
    values = (start_point, end_point, price_per_seat, total_seats, total_seats)

    cur.execute(sql, values)
    conn.commit()
    conn.close()

    print("✔ Route added successfully!")


# ----------------------------
# SHOW ROUTES
# ----------------------------
def show_routes():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM routes")
    routes = cur.fetchall()

    print("\nAvailable Routes:")
    print("------------------------------")

    for r in routes:
        print(f"Route ID: {r[0]}, {r[1]} → {r[2]}, Price: {r[3]}, Seats Left: {r[5]}")

    conn.close()


# ----------------------------
# BOOK SEAT
# ----------------------------
def book_seat(route_id, passenger_name, seats):
    conn = get_connection()
    cur = conn.cursor()

    # Check availability
    cur.execute("SELECT price_per_seat, available_seats FROM routes WHERE route_id = %s", (route_id,))
    data = cur.fetchone()

    if not data:
        print("❌ Route not found!")
        return

    price, available = data

    if seats > available:
        print("❌ Not enough seats!")
        return

    total_price = price * seats
    new_available = available - seats

    # Insert booking
    sql = """
    INSERT INTO bookings (route_id, passenger_name, seats, total_price)
    VALUES (%s, %s, %s, %s)
    """
    cur.execute(sql, (route_id, passenger_name, seats, total_price))

    # Update seats
    cur.execute("UPDATE routes SET available_seats = %s WHERE route_id = %s",
                (new_available, route_id))

    conn.commit()
    conn.close()

    print("🎉 Booking successful!")
    print("Total Price:", total_price)


# ----------------------------
# MAIN MENU
# ----------------------------
print("=== BUS RESERVATION SYSTEM ===")

print("\n1. Add Route")
print("2. View Routes")
print("3. Book Seat")

choice = int(input("\nEnter choice: "))

if choice == 1:
    start = input("Start Point: ")
    end = input("End Point: ")
    price = int(input("Price per seat: "))
    total = int(input("Total seats: "))
    add_route(start, end, price, total)

elif choice == 2:
    show_routes()

elif choice == 3:
    route_id = int(input("Route ID: "))
    name = input("Passenger Name: ")
    seats = int(input("Seats to book: "))
    book_seat(route_id, name, seats)

else:
    print("Invalid choice!")
