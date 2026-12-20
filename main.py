from datetime import datetime
from mysql.connector import Error
from db_config import get_connection


def validate_date(date_str):
    """Validates date string in YYYY-MM-DD format."""
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def add_customer():
    name = input("Enter Customer Full Name: ").strip()
    phone = input("Enter 10-digit Phone Number: ").strip()
    email = input("Enter Email (optional): ").strip() or None

    if not name or not phone.isdigit() or len(phone) < 10:
        print("Validation Error: Please enter a valid name and numeric phone number (min 10 digits).")
        return

    conn = get_connection()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        query = "INSERT INTO customers (full_name, phone, email) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, phone, email))
        conn.commit()
        print(f"Customer added successfully! Customer ID: {cursor.lastrowid}")
    except Error as err:
        print(f"Error adding customer: {err}")
    finally:
        cursor.close()
        conn.close()


def view_venues():
    conn = get_connection()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("SELECT venue_id, venue_name, capacity, price_per_day, status FROM venues")
        rows = cursor.fetchall()
        print("\n--- Available Venues & Inventory ---")
        if not rows:
            print("No venues found.")
        for r in rows:
            print(f"ID: {r[0]} | {r[1]} | Capacity: {r[2]} | Price/Day: ₹{r[3]} | Status: {r[4]}")
    except Error as err:
        print(f"Error fetching venues: {err}")
    finally:
        cursor.close()
        conn.close()


def create_booking():
    try:
        customer_id = int(input("Enter Customer ID: ").strip())
        venue_id = int(input("Enter Venue ID: ").strip())
    except ValueError:
        print("Validation Error: Customer ID and Venue ID must be integers.")
        return

    event_date = input("Enter Event Date (YYYY-MM-DD): ").strip()
    if not validate_date(event_date):
        print("Validation Error: Invalid date format. Use YYYY-MM-DD.")
        return

    event_type = input("Enter Event Type (e.g., Wedding, Birthday, Seminar): ").strip()
    if not event_type:
        print("Validation Error: Event type cannot be empty.")
        return

    conn = get_connection()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        # Check for double booking on the same date & venue
        check_query = """
            SELECT booking_id FROM bookings
            WHERE venue_id = %s AND event_date = %s AND booking_status != 'Cancelled'
        """
        cursor.execute(check_query, (venue_id, event_date))
        if cursor.fetchone():
            print("Conflict Error: This venue is already booked on that date.")
            return

        insert_query = """
            INSERT INTO bookings (customer_id, venue_id, event_date, event_type)
            VALUES (%s, %s, %s, %s)
        """
        cursor.execute(insert_query, (customer_id, venue_id, event_date, event_type))
        conn.commit()
        print(f"Booking created successfully! Booking ID: {cursor.lastrowid}")
    except Error as err:
        print(f"Error creating booking: {err}")
    finally:
        cursor.close()
        conn.close()


def view_bookings():
    """Uses SQL INNER JOIN to combine bookings, customers, and venues."""
    conn = get_connection()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        query = """
            SELECT b.booking_id, c.full_name, c.phone, v.venue_name,
                   b.event_date, b.event_type, b.booking_status
            FROM bookings b
            INNER JOIN customers c ON b.customer_id = c.customer_id
            INNER JOIN venues v ON b.venue_id = v.venue_id
            ORDER BY b.event_date ASC
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        print("\n--- All Bookings ---")
        if not rows:
            print("No bookings found.")
        for r in rows:
            print(f"ID: {r[0]} | Customer: {r[1]} ({r[2]}) | Venue: {r[3]} | Date: {r[4]} | Type: {r[5]} | Status: {r[6]}")
    except Error as err:
        print(f"Error retrieving bookings: {err}")
    finally:
        cursor.close()
        conn.close()


def update_booking_status():
    try:
        booking_id = int(input("Enter Booking ID to update: ").strip())
    except ValueError:
        print("Validation Error: Booking ID must be an integer.")
        return

    new_status = input("Enter New Status (Confirmed / Pending / Cancelled): ").strip().capitalize()
    if new_status not in ("Confirmed", "Pending", "Cancelled"):
        print("Validation Error: Status must be Confirmed, Pending, or Cancelled.")
        return

    conn = get_connection()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        query = "UPDATE bookings SET booking_status = %s WHERE booking_id = %s"
        cursor.execute(query, (new_status, booking_id))
        conn.commit()
        if cursor.rowcount == 0:
            print(f"No booking found with ID {booking_id}.")
        else:
            print("Booking status updated successfully!")
    except Error as err:
        print(f"Error updating booking: {err}")
    finally:
        cursor.close()
        conn.close()


def delete_booking():
    try:
        booking_id = int(input("Enter Booking ID to delete: ").strip())
    except ValueError:
        print("Validation Error: Booking ID must be an integer.")
        return

    conn = get_connection()
    if not conn:
        return

    try:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM bookings WHERE booking_id = %s", (booking_id,))
        conn.commit()
        if cursor.rowcount == 0:
            print(f"No booking found with ID {booking_id}.")
        else:
            print("Booking deleted successfully!")
    except Error as err:
        print(f"Error deleting booking: {err}")
    finally:
        cursor.close()
        conn.close()


def main():
    while True:
        print("\n==========================================")
        print("  Student & Venue Database Management     ")
        print("==========================================")
        print("1. Add Customer")
        print("2. View Venues & Inventory")
        print("3. Create Booking")
        print("4. View All Bookings (SQL JOIN)")
        print("5. Update Booking Status")
        print("6. Delete Booking")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_customer()
        elif choice == "2":
            view_venues()
        elif choice == "3":
            create_booking()
        elif choice == "4":
            view_bookings()
        elif choice == "5":
            update_booking_status()
        elif choice == "6":
            delete_booking()
        elif choice == "7":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


if __name__ == "__main__":
    main()