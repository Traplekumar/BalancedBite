import sqlite3

# Creates or opens a database file named 'inventory_db.db'
connection = sqlite3.connect("databases/inventory_db.db")
print("Database created and connected successfully!")
cursor = connection.cursor()

# SQL command to create a table
create_table_query = """
CREATE TABLE IF NOT EXISTS GroceryInventory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date_purchased TEXT,
    quantity INTEGER
);
"""

# Use a context manager to manage the connection and cursor
with sqlite3.connect("databases/inventory_db.db") as connection:
    cursor = connection.cursor()
    cursor.execute(create_table_query)
    connection.commit()  # Save the changes
    print("Table 'GroceryInventory' created successfully!")

######################################################################

# Creates or opens a database file named 'food_nutient_history.db'
connection = sqlite3.connect("databases/food_nutient_history.db")
print("Database created and connected successfully!")
cursor = connection.cursor()

# SQL command to create a table
create_table_query = """
CREATE TABLE IF NOT EXISTS NutrientHistory (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    food_name TEXT,
    date_consumed TEXT
);
"""

# Use a context manager to manage the connection and cursor
with sqlite3.connect("databases/food_nutient_history.db") as connection:
    cursor = connection.cursor()
    cursor.execute(create_table_query)
    connection.commit()  # Save the changes
    print("Table 'NutrientHistory' created successfully!")
