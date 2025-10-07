-- Sample Data for Vacations System
-- Execute this after the system initializes the tables

USE vacations_db;

-- Insert sample countries (if not already present)
INSERT IGNORE INTO countries (country_name) VALUES 
('Italy'),
('Spain'),
('France'),
('Greece'),
('Japan'),
('Argentina'),
('Brazil'),
('Mexico'),
('Portugal'),
('Thailand');

-- Insert sample admin user (password: Admin123!)
-- Note: You should run the app first to create this user via registration
-- or update the password hash below with the actual hashed password from your system

-- Insert sample vacations
INSERT INTO vacations (country_id, destination, description, start_date, end_date, price, image_filename) VALUES
(1, 'Rome', 'Explore the ancient ruins of Rome including the Colosseum, Roman Forum, and Vatican City', '2024-06-01', '2024-06-10', 1500.00, 'italy.jpg'),
(1, 'Venice', 'Experience the romantic canals of Venice, gondola rides, and historic architecture', '2024-08-15', '2024-08-22', 1800.00, 'venice.webp'),
(2, 'Barcelona', 'Discover the vibrant culture of Barcelona, visit Sagrada Familia and enjoy Mediterranean beaches', '2024-07-01', '2024-07-08', 1200.00, 'spain.jpeg'),
(3, 'Paris', 'The City of Lights - Eiffel Tower, Louvre Museum, and exquisite French cuisine', '2024-09-10', '2024-09-17', 2000.00, 'france.jpeg'),
(4, 'Athens & Islands', 'Ancient history in Athens plus relaxing island getaway in Santorini', '2024-10-01', '2024-10-12', 1600.00, 'greece.jpg'),
(5, 'Tokyo & Kyoto', 'Modern Tokyo and traditional Kyoto - the best of both worlds in Japan', '2024-11-05', '2024-11-15', 2500.00, 'japan.avif'),
(6, 'Buenos Aires', 'Tango, steaks, and South American charm in Argentina capital', '2025-01-15', '2025-01-25', 1400.00, 'argentina.jpg'),
(7, 'Rio de Janeiro', 'Beaches, carnival spirit, and Christ the Redeemer in Brazil', '2025-02-01', '2025-02-10', 1300.00, 'brazil.jpg'),
(8, 'Cancún', 'Paradise beaches and Mayan ruins in Mexican Caribbean', '2024-12-20', '2024-12-28', 1100.00, 'mexico.webp'),
(9, 'Lisbon & Porto', 'Charming Portuguese cities with amazing food and wine', '2025-03-01', '2025-03-10', 1350.00, 'portugal.avif'),
(10, 'Bangkok & Phuket', 'Thai temples, street food, and tropical island paradise', '2025-04-01', '2025-04-12', 1450.00, 'thailand.webp');

-- Note: To add sample likes, you need user IDs
-- Run these commands after creating users through the application:
-- 
-- Example:
-- INSERT INTO likes (user_id, vacation_id) VALUES (2, 1);  -- User 2 likes Rome
-- INSERT INTO likes (user_id, vacation_id) VALUES (2, 3);  -- User 2 likes Barcelona
-- INSERT INTO likes (user_id, vacation_id) VALUES (3, 1);  -- User 3 likes Rome
-- INSERT INTO likes (user_id, vacation_id) VALUES (3, 4);  -- User 3 likes Paris

-- Verify the data
SELECT 'Countries:' as Info, COUNT(*) as Count FROM countries
UNION ALL
SELECT 'Vacations:', COUNT(*) FROM vacations
UNION ALL
SELECT 'Users:', COUNT(*) FROM users
UNION ALL
SELECT 'Likes:', COUNT(*) FROM likes;

SELECT * FROM vacations ORDER BY start_date;

