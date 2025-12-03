import sqlite3
from datetime import datetime
from groceries import groceries


INVENTORY_DB_NAME = "databases/inventory_db.db"
INVENTORY_TABLE_NAME = "GroceryInventory"
NUTRIENT_HISTORY_DB_NAME = "databases/food_nutient_history.db"
NUTRIENT_TABLE_NAME = "NutrientHistory"


def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


##################################### INVENTEORY DB #####################################


def tool_fetch_inventory():
    """
    This tool is used to fetch the groceries inventory from the databse.
    Return:
        A list of tuple which contains information in (name, date_purchased, quantity) format.
        For Example - [('tomato', '26-12-2025', 3), ('potato', '28-12-2025', 1)]
    """
    with sqlite3.connect(INVENTORY_DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute(
            f"SELECT name, date_purchased, quantity from {INVENTORY_TABLE_NAME}"
        )
        result = cur.fetchall()
        print(result)
        return result


def find_item(item_name: str):
    with sqlite3.connect(INVENTORY_DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute(
            f"SELECT quantity FROM {INVENTORY_TABLE_NAME} WHERE name = ?", (item_name,)
        )
        quantity = cur.fetchone()
        print(quantity)
        return quantity


def tool_add_item(item_name: str, quantity: int):
    if not find_item(item_name=item_name):
        timestamp = get_timestamp()
        with sqlite3.connect(INVENTORY_DB_NAME) as conn:
            cur = conn.cursor()
            cur.execute(
                f"INSERT INTO {INVENTORY_TABLE_NAME} (name, date_purchased, quantity) VALUES (?, ?, ?)",
                (item_name, timestamp, quantity),
            )
            conn.commit()


def tool_update_grocery(food_quantity: list | None = None):
    """
    This is is used for updating the inventory amount in dataabase. It takes input a list, iterate over each element (food, quantity)
    and update the database.
    Args:
        food_quantity (list(tuple)): tuple of grocery and quantity. Example - [(spinach, 100), (apple, 20), (potato, 80)]
    """
    if food_quantity is not None:
        for element in food_quantity:
            grocery, quantity = element[0], element[1]
            cur_quantity = find_item(item_name=grocery)
            if cur_quantity:
                with sqlite3.connect(INVENTORY_DB_NAME) as conn:
                    cur = conn.cursor()
                    cur.execute(
                        f"UPDATE {INVENTORY_TABLE_NAME} SET quantity=? WHERE name=?",
                        (max(cur_quantity[0] - quantity, 0), grocery),
                    )
                    conn.commit()
        return "updated the groceries"


def tool_test_data_insertion():
    with sqlite3.connect(INVENTORY_DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute(
            f"INSERT INTO GroceryInventory (name, date_purchased, quantity) VALUES ('spinach', '2025-11-26', 4)"
        )
        cur.execute(
            f"INSERT INTO GroceryInventory (name, date_purchased, quantity) VALUES ('tomato', '2025-11-26', 3)"
        )
        cur.execute(
            f"INSERT INTO GroceryInventory (name, date_purchased, quantity) VALUES ('potato', '2025-11-28', 1)"
        )
        conn.commit()


##################################### NUTRIENT DB #####################################


def tool_add_food_nutrient_history(
    food_name: str | None = None, timestamp: str | None = None
):
    """
    This tool is used for updating the SQL database. This will help store what user has ate over a period of time.
    Args:
        food_name (str): name of the food that the user ate
        timestamp (str): timestamp when the user ate the dish

    """
    if food_name != None and timestamp != None:
        with sqlite3.connect(NUTRIENT_HISTORY_DB_NAME) as conn:
            cur = conn.cursor()
            cur.execute(
                f"INSERT INTO {NUTRIENT_TABLE_NAME} (food_name, date_consumed) VALUES (?, ?)",
                (food_name, timestamp),
            )
            conn.commit()


def tool_fetch_food_nutrient_history():
    """
    This tool is used for fetching what user has consumedf for past 14 days. It feched food name and time when it was consumed.
    Returns:
        A list of tuple: it gives food consumed and the timestamp when it is consumed.
        For example - [('baigan bhrta', '2025-11-29'), ('aloo methi', '2025-11-30'), ('palak paneer', '2025-12-01')]
    """
    with sqlite3.connect(NUTRIENT_HISTORY_DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute(
            f"SELECT food_name, date_consumed FROM {NUTRIENT_TABLE_NAME} ORDER BY datetime(date_consumed) LIMIT 56"
        )
        result = cur.fetchall()
        print(result)
        return result


def mock_nutrient_entries():
    with sqlite3.connect(NUTRIENT_HISTORY_DB_NAME) as conn:
        cur = conn.cursor()
        cur.execute(
            f"INSERT INTO {NUTRIENT_TABLE_NAME} (food_name, date_consumed) VALUES ('palak paneer', '2025-12-01')"
        )
        cur.execute(
            f"INSERT INTO {NUTRIENT_TABLE_NAME} (food_name, date_consumed) VALUES ('aloo methi', '2025-11-30')"
        )
        cur.execute(
            f"INSERT INTO {NUTRIENT_TABLE_NAME} (food_name, date_consumed) VALUES ('baigan bhrta', '2025-11-29')"
        )
        result = cur.fetchall()
        return result


if __name__ == "__main__":
    print("Inserting Mock data...")
    tool_test_data_insertion()
    mock_nutrient_entries()
    # tool_fetch_inventory()
    # find_item("spinach")
    tool_fetch_food_nutrient_history()
    # print(datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
