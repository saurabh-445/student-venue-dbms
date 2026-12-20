# Student & Venue Database Management System (Python & MySQL)

A database-backed CRUD CLI application built using Python and MySQL to manage customers, venue inventory, and event bookings.

## Features
- **Normalized Relational Schema**: Separate `customers`, `venues`, and `bookings` tables connected via Primary and Foreign Keys.
- **Optimized SQL Queries**: Uses `INNER JOIN` to display combined booking details, `UNIQUE`/`CHECK` constraints, and indexes on `event_date` and `phone`.
- **Conflict Prevention**: Prevents double-booking the same venue on the same date.
- **Input Validation & Exception Handling**: Validates dates, numeric IDs, and phone numbers in Python, with `try/except` handling for database errors and parameterized queries (`%s`) to prevent SQL injection.

## Setup & How to Run
1. Open **MySQL Workbench** and run `schema.sql` to create the `venue_dbms` database, tables, indexes, and sample data.
2. Install the Python MySQL connector:
   ```bash
   pip install mysql-connector-python