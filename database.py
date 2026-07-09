import sqlite3 as sql

con = sql.connect("inventory.db")
cur = con.cursor()
cur.execute(''' create table if not exists users(
id integer primary key autoincrement,
name varchar not null,
email varchar not null,
password varchar not null,
aboutMyself varchar not null,
role varchar not null
) ''')


cur.execute(''' create table if not exists flights(
id integer primary key autoincrement,
flight_number varchar not null,
origin varchar not null,
departure_time varchar not null,
arrival_time varchar not null,
seat_number varchar not null
) ''')

# Enable Foreign keys
cur.execute("PRAGMA foreign_keys = ON")

# Add user in column to flights table
# cur.execute('''
# ALTER TABLE FLIGHTS
# ADD COLUMN user_id INTEGER
# ''')
