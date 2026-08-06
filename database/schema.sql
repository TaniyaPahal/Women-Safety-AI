-- ===========================================
-- Women Safety AI Database Schema
-- ===========================================

DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS history;

-- ===========================================
-- USERS TABLE
-- ===========================================

CREATE TABLE users (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT NOT NULL,

    email TEXT UNIQUE NOT NULL,

    phone TEXT NOT NULL,

    gender TEXT NOT NULL,

    age INTEGER NOT NULL,

    address TEXT NOT NULL,

    emergency_name TEXT NOT NULL,

    emergency_phone TEXT NOT NULL,

    password TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

-- ===========================================
-- HISTORY TABLE
-- ===========================================

CREATE TABLE history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    user_id INTEGER,

    message TEXT NOT NULL,

    risk TEXT NOT NULL,

    advice TEXT NOT NULL,

    date TEXT NOT NULL,

    FOREIGN KEY(user_id) REFERENCES users(id)

);

-- ===========================================
-- SAMPLE USER
-- ===========================================

INSERT INTO users
(name,email,phone,gender,age,address,
emergency_name,emergency_phone,password)

VALUES(

'Demo User',

'demo@gmail.com',

'9876543210',

'Female',

21,

'New Delhi',

'Mother',

'9876543211',

'123456'

);

-- ===========================================
-- SAMPLE HISTORY
-- ===========================================

INSERT INTO history
(user_id,message,risk,advice,date)

VALUES

(
1,
'Someone is following me.',
'Danger',
'Call Police (100) immediately and move to a crowded place.',
'31-07-2026 10:30'
),

(
1,
'Walking alone at night.',
'Alert',
'Stay alert and inform a trusted person.',
'31-07-2026 11:00'
),

(
1,
'Reached home safely.',
'Safe',
'No immediate danger detected.',
'31-07-2026 12:00'
);