-- Verdora Database Schema
-- MySQL Database for Online Plant Shopping and Nature Awareness System

CREATE DATABASE IF NOT EXISTS verdora_db;
USE verdora_db;

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(100),
    phone VARCHAR(15),
    address TEXT,
    city VARCHAR(50),
    state VARCHAR(50),
    pincode VARCHAR(10),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Categories Table
CREATE TABLE IF NOT EXISTS categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL,
    category_type ENUM('plant', 'product') NOT NULL,
    description TEXT,
    image_url VARCHAR(255)
);

-- Plants Table
CREATE TABLE IF NOT EXISTS plants (
    plant_id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT,
    plant_name VARCHAR(100) NOT NULL,
    scientific_name VARCHAR(100),
    description TEXT,
    origin VARCHAR(100),
    uses TEXT,
    benefits TEXT,
    precautions TEXT,
    care_instructions TEXT,
    price DECIMAL(10, 2) NOT NULL,
    discount_percent INT DEFAULT 0,
    stock_quantity INT DEFAULT 0,
    image_url VARCHAR(255),
    is_bestseller BOOLEAN DEFAULT FALSE,
    is_featured BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

-- Products Table (Seeds, Fertilizers, Pots, Decor)
CREATE TABLE IF NOT EXISTS products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    category_id INT,
    product_name VARCHAR(100) NOT NULL,
    description TEXT,
    specifications TEXT,
    price DECIMAL(10, 2) NOT NULL,
    discount_percent INT DEFAULT 0,
    stock_quantity INT DEFAULT 0,
    image_url VARCHAR(255),
    is_bestseller BOOLEAN DEFAULT FALSE,
    is_featured BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

-- Cart Table
CREATE TABLE IF NOT EXISTS cart (
    cart_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    item_type ENUM('plant', 'product') NOT NULL,
    item_id INT NOT NULL,
    quantity INT DEFAULT 1,
    added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
);

-- Orders Table
CREATE TABLE IF NOT EXISTS orders (
    order_id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT,
    order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_amount DECIMAL(10, 2) NOT NULL,
    discount_amount DECIMAL(10, 2) DEFAULT 0,
    final_amount DECIMAL(10, 2) NOT NULL,
    order_status ENUM('pending', 'confirmed', 'shipped', 'delivered', 'cancelled') DEFAULT 'pending',
    shipping_address TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Order Items Table
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    item_type ENUM('plant', 'product') NOT NULL,
    item_id INT NOT NULL,
    quantity INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    discount_percent INT DEFAULT 0,
    subtotal DECIMAL(10, 2) NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(order_id) ON DELETE CASCADE
);

-- Payments Table
CREATE TABLE IF NOT EXISTS payments (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    order_id INT,
    payment_method ENUM('razorpay', 'paypal', 'card', 'upi', 'cod') NOT NULL,
    payment_status ENUM('pending', 'completed', 'failed', 'refunded') DEFAULT 'pending',
    transaction_id VARCHAR(100),
    amount DECIMAL(10, 2) NOT NULL,
    payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (order_id) REFERENCES orders(order_id)
);

-- Events Table
CREATE TABLE IF NOT EXISTS events (
    event_id INT AUTO_INCREMENT PRIMARY KEY,
    event_name VARCHAR(150) NOT NULL,
    event_type ENUM('plantation_drive', 'donation', 'workshop', 'learning_session', 'lab_showcase') NOT NULL,
    description TEXT,
    event_date DATE,
    event_time TIME,
    location VARCHAR(200),
    image_url VARCHAR(255),
    registration_link VARCHAR(255),
    max_participants INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Event Registrations Table
CREATE TABLE IF NOT EXISTS event_registrations (
    registration_id INT AUTO_INCREMENT PRIMARY KEY,
    event_id INT,
    user_id INT,
    registration_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status ENUM('registered', 'attended', 'cancelled') DEFAULT 'registered',
    FOREIGN KEY (event_id) REFERENCES events(event_id),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- Contact Messages Table
CREATE TABLE IF NOT EXISTS contact_messages (
    message_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    phone VARCHAR(15),
    subject VARCHAR(200),
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_read BOOLEAN DEFAULT FALSE
);

-- Insert Sample Categories
INSERT INTO categories (category_name, category_type, description) VALUES
('Rare Plants', 'plant', 'Unique and exotic plant varieties'),
('Ayurvedic Plants', 'plant', 'Medicinal plants used in Ayurveda'),
('Decorative Plants', 'plant', 'Beautiful ornamental plants for home and garden'),
('Edible Plants', 'plant', 'Plants you can grow and eat'),
('Stock Plants', 'plant', 'Popular and commonly available plants'),
('Fertilizers', 'product', 'Organic and chemical fertilizers for plant growth'),
('Seeds', 'product', 'High-quality seeds for various plants'),
('Organic Produce', 'product', 'Fresh organic fruits and vegetables'),
('Pots & Planters', 'product', 'Decorative pots and planters in various sizes'),
('Garden Decor', 'product', 'Beautiful decorations for your garden');

-- Insert Sample Plants
INSERT INTO plants (category_id, plant_name, scientific_name, description, origin, uses, benefits, precautions, price, discount_percent, stock_quantity, is_bestseller, is_featured) VALUES
(1, 'Monstera Deliciosa', 'Monstera deliciosa', 'Stunning tropical plant with iconic split leaves', 'Central America', 'Indoor decoration, air purification', 'Improves air quality, adds aesthetic appeal', 'Toxic to pets, keep away from children', 899.00, 10, 25, TRUE, TRUE),
(2, 'Tulsi (Holy Basil)', 'Ocimum sanctum', 'Sacred plant with medicinal properties', 'India', 'Religious worship, medicinal purposes, tea', 'Boosts immunity, reduces stress, antibacterial', 'Pregnant women should consult doctor', 199.00, 0, 50, TRUE, FALSE),
(3, 'Snake Plant', 'Sansevieria trifasciata', 'Low-maintenance plant perfect for beginners', 'West Africa', 'Indoor decoration, air purification', 'Releases oxygen at night, removes toxins', 'Mildly toxic if ingested', 299.00, 15, 40, TRUE, TRUE),
(4, 'Tomato Plant', 'Solanum lycopersicum', 'Grow fresh tomatoes at home', 'South America', 'Home gardening, fresh vegetables', 'Fresh organic produce, cost-effective', 'Requires regular watering and sunlight', 149.00, 5, 60, FALSE, FALSE),
(5, 'Money Plant', 'Epipremnum aureum', 'Popular indoor plant believed to bring prosperity', 'Southeast Asia', 'Indoor decoration, air purification', 'Easy care, improves indoor air quality', 'Toxic to pets', 179.00, 0, 100, TRUE, FALSE);

-- Insert Sample Products
INSERT INTO products (category_id, product_name, description, specifications, price, discount_percent, stock_quantity, is_bestseller, is_featured) VALUES
(6, 'Organic Vermicompost', 'Premium quality vermicompost for healthy plant growth', '5 kg pack, 100% organic', 249.00, 10, 80, TRUE, TRUE),
(7, 'Vegetable Seeds Mix', 'Assorted vegetable seeds for kitchen garden', 'Contains 10 varieties', 399.00, 5, 50, FALSE, TRUE),
(8, 'Organic Tomatoes', 'Fresh organic tomatoes from local farms', '1 kg pack', 89.00, 0, 30, FALSE, FALSE),
(9, 'Ceramic Planter Set', 'Set of 3 beautiful ceramic planters', 'Small, Medium, Large sizes', 799.00, 20, 25, TRUE, TRUE),
(10, 'Garden Gnome Statue', 'Charming garden decoration', 'Weather-resistant, 12 inches tall', 599.00, 15, 15, FALSE, FALSE);

-- Insert Sample Events
INSERT INTO events (event_name, event_type, description, event_date, event_time, location, max_participants) VALUES
('Urban Plantation Drive 2025', 'plantation_drive', 'Join us in planting 1000 trees across the city', '2025-01-15', '08:00:00', 'Central Park, City Center', 200),
('Ayurvedic Plants Workshop', 'workshop', 'Learn about medicinal plants and their uses', '2025-01-20', '10:00:00', 'Verdora Community Center', 50),
('Plant Care Learning Session', 'learning_session', 'Master the art of plant care and maintenance', '2025-01-25', '14:00:00', 'Online via Zoom', 100),
('Donation Drive for Green Schools', 'donation', 'Donate plants and gardening supplies to schools', '2025-02-01', '09:00:00', 'Multiple Locations', 500),
('Lab-Grown Plants Showcase', 'lab_showcase', 'Explore the future of plant cultivation', '2025-02-10', '11:00:00', 'Verdora Innovation Lab', 75);
