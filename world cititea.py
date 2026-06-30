
import sqlite3
import pandas as pd

conn = sqlite3.connect('cities.db')

conn.execute('DROP TABLE IF EXISTS City;')

conn.execute("""
CREATE TABLE City (
    City_Id    INTEGER  PRIMARY KEY,
    City_Name  TEXT     NOT NULL UNIQUE,
    Country    TEXT     NOT NULL,
    Population INTEGER,
    Is_Capital TEXT     DEFAULT 'No'
);
""")
conn.commit()
print("Table created succesfully!")

conn.execute("INSERT INTO City VALUES (1, 'Tokyo', 'Japan', 13960000, 'Yes');")
conn.execute("INSERT INTO City VALUES (2, 'Nairobi', 'Kenya', 4397000, 'Yes');")
conn.execute("INSERT INTO City VALUES (3, 'Mumbai', 'India', 20667656, 'No');")
conn.execute("INSERT INTO City VALUES (4, 'Sao Paulo', 'Brazil', 12325232, 'No');")
conn.execute("INSERT INTO City VALUES (5, 'London', 'UK', 9541000, 'Yes');")
conn.execute("INSERT INTO City (City_Id, City_Name, Country) VALUES (6, 'Sydney', 'Australia');")
conn.commit()

print("Rows Inserted Succesfully!")
cities = pd.read_sql("SELECT * FROM City;",conn)
conn.commit()
except Exception as e:
conn.rollback()
print("Rejected:"e)
print("City_Id 1 already belongs to Tokyo - PRIMARY KEY must be unique.")

print("\n--- Testing PRIMARY KEY ---")
try:
    conn.execute("INSERT INTO City VALUES(1, 'Berlin', 'NULL', 3645000, 'Yes');")
    conn.commit()
except  Exception as e:
    conn.rollback()
    print(("Rejected:", e))
    print("Country is not NULL - every row must provide a country value.")

print("\n--- Testing UNIQUE ---")
try:
    conn.execute("INSERT INTO City VALUES(8, 'Tokyo',Japan, '99999', 'No');")
    conn.commit()
except Exception as e:
    conn.rollback()
    print("Rejected:", e)
    print("City_Name is UNIQUE -  'Tokyo' is already in the table")

    print("\n--- DEFAULT value check for Sydney ---")
    Sydney = pd.read_sql("""SELECT City_Name, Country, Is_Capital
        FROM City
        WHERE City_Name == 'Sydney';""", conn)
print(Sydney)
print("Is_Capital was not given - DEFAULT 'No' was used automatically.")

print("\n--- NULL in the Population column ---")
all_cities = pd.read_sql("""SELECT City_Name, Country, Population
FROM City;""", conn)
print(all_cities)
missing = pd.read_sql("""SELECT City_Name FROM City
WHERE Population IS NULL;""", conn)
print("Cities with no population data:")
print(missing)
has_data = pd.read_sql("""SELECT City_Name, Population FROM City
WHERE Population IS NOT NULL;""", conn)
print("Cities with population data:")
print(has_data)
conn.close()