-- Create the database
CREATE DATABASE IF NOT EXISTS venue_dbms;
USE venue_dbms;

-- 1. Customers Table (Normalized entity)
CREATE TABLE IF NOT EXISTS customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(15) NOT NULL UNIQUE,
    email VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 2. Venues / Inventory Table
CREATE TABLE IF NOT EXISTS venues (
    venue_id INT AUTO_INCREMENT PRIMARY KEY,
    venue_name VARCHAR(100) NOT NULL UNIQUE,
    capacity INT NOT NULL CHECK (capacity > 0),
    price_per_day DECIMAL(10, 2) NOT NULL CHECK (price_per_day >= 0),
    status ENUM('Available', 'Maintenance') DEFAULT 'Available'
);

-- 3. Bookings Table (Links Customers & Venues via Foreign Keys)
CREATE TABLE IF NOT EXISTS bookings (
    booking_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    venue_id INT NOT NULL,
    event_date DATE NOT NULL,
    event_type VARCHAR(50) NOT NULL,
    booking_status ENUM('Confirmed', 'Pending', 'Cancelled') DEFAULT 'Confirmed',
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id) ON DELETE CASCADE,
    FOREIGN KEY (venue_id) REFERENCES venues(venue_id) ON DELETE RESTRICT
);

-- Indexes for fast retrieval
CREATE INDEX idx_event_date ON bookings(event_date);
CREATE INDEX idx_customer_phone ON customers(phone);

-- Sample Seed Data
INSERT IGNORE INTO venues (venue_name, capacity, price_per_day, status) VALUES
('Main Outdoor Lawn', 800, 45000.00, 'Available'),
('AC Indoor Hall', 250, 25000.00, 'Available'),
('Conference Room A', 80, 8000.00, 'Available');

INSERT IGNORE INTO customers (full_name, phone, email) VALUES
('Rahul Sharma', '9876543210', 'rahul.sharma@example.com'),
('Priya Verma', '9123456780', 'priya.verma@example.com');

INSERT INTO bookings (customer_id, venue_id, event_date, event_type, booking_status)
SELECT 1, 1, '2026-12-28', 'Wedding', 'Confirmed'
WHERE NOT EXISTS (
    SELECT 1 FROM bookings WHERE venue_id = 1 AND event_date = '2026-12-28'
);