# import os 
# password  = os.getenv("MYSQL_PASSWORD")
#  import pandas as pd
#  import mysql.connector
#  from pathlib import Path

#  # 1. Locate and read CSV
#  PROJECT_DIR = Path(__file__).resolve().parent.parent
#  CSV_PATH = PROJECT_DIR / "Data" / "Cleaned" / "products_clean.csv"

#  df = pd.read_csv(CSV_PATH)
#  print("CSV rows:", len(df))

#  # 2. Connect to MySQL
#  conn = None
#   cursor = None

# # try:
#      conn = mysql.connector.connect(
#          host="localhost",
#          user="ecommerce_app",
#         password="",
#          database="ecommerce360"
#      )

#      print("MySQL connected successfully!")

#      cursor = conn.cursor()

# #     # 3. Prepare data
#      sql = """
# #     INSERT INTO products_staging (
# #         product_id, product_name, category, subcategory,
# #         brand, unit_cost, list_price, supplier_id, product_status
# #     )
# #     VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
# #     """

#      data = [
#          tuple(None if pd.isna(value) else value for value in row)
#          for row in df.itertuples(index=False, name=None)
#      ]

# #     # 4. Insert records
#     cursor.executemany(sql, data)
#      conn.commit()
#      print("Inserted products:", cursor.rowcount)

#  except Exception as e:
#      if conn and conn.is_connected():
#          conn.rollback()
#      print("ERROR:", e)

#  finally:
#      if cursor:
#          cursor.close()

#      if conn and conn.is_connected():
#          conn.close()
#          print("MySQL connection closed.")


# import pandas as pd
# import mysql.connector
# from pathlib import Path

# #  1. Locate CSV
#  PROJECT_DIR = Path(__file__).resolve().parent.parent
#  CSV_PATH = PROJECT_DIR / "Data" / "Cleaned" / "campaigns_clean.csv"

#  df = pd.read_csv(CSV_PATH)
#  print("CSV rows:", len(df))

#  conn = None
#  cursor = None

#  try:
#     #   2. Connect to MySQL
#      conn = mysql.connector.connect(
#         host="localhost",
#          user="ecommerce_app",
#          password="",
#          database="ecommerce360"
#      )

#      print("MySQL connected successfully!")

#      cursor = conn.cursor()

#      # 3. Insert campaigns
#      sql = """
# #     INSERT INTO campaigns_staging (
# #         campaign_id, campaign_name, channel,
# #         start_date, end_date, marketing_spend, target_audience
# #     )
# #     VALUES (%s, %s, %s, %s, %s, %s, %s)
# #     """

#     data = [
#          tuple(None if pd.isna(value) else value for value in row)
#          for row in df.itertuples(index=False, name=None)
#      ]

#      cursor.executemany(sql, data)
#      conn.commit()

#      print("Inserted campaigns:", cursor.rowcount)

#  except Exception as e:
#      if conn and conn.is_connected():
#          conn.rollback()
#      print("ERROR:", e)

#  finally:
#      if cursor:
#         cursor.close()

#     if conn and conn.is_connected():
#         conn.close()
#          print("MySQL connection closed.")


#  import pandas as pd
#  import mysql.connector
#  from pathlib import Path

# # # 1. Load cleaned orders
#  PROJECT_DIR = Path(__file__).resolve().parent.parent
#  CSV_PATH = PROJECT_DIR / "Data" / "Cleaned" / "orders_clean.csv"

#  df = pd.read_csv(CSV_PATH)
#  print("CSV rows:", len(df))

#  conn = None
#  cursor = None

#  try:
#      # 2. Connect to MySQL
#      conn = mysql.connector.connect(
#          host="localhost",
#          user="ecommerce_app",
#          password="",
#          database="ecommerce360"
#      )

#      print("MySQL connected successfully!")

# #     cursor = conn.cursor()

# #     # 3. Insert orders
#     sql = """
#     INSERT INTO orders_staging (
#         order_id, customer_id, order_date, order_status,
#         sales_channel, campaign_name, shipping_city,
#         shipping_state, shipping_fee, tax_amount,
#         order_total, delivery_date
#     )
#     VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
#     """

#     data = [
#         tuple(None if pd.isna(value) else value for value in row)
#         for row in df.itertuples(index=False, name=None)
#     ]

#     cursor.executemany(sql, data)
#     conn.commit()

#     print("Inserted orders:", cursor.rowcount)

# except Exception as e:
#     if conn and conn.is_connected():
#         conn.rollback()
#     print("ERROR:", e)

# finally:
#     if cursor:
#         cursor.close()

#     if conn and conn.is_connected():
#         conn.close()
#         print("MySQL connection closed.")


# import pandas as pd
# import mysql.connector
# from pathlib import Path

# # 1. Load cleaned order items
# PROJECT_DIR = Path(__file__).resolve().parent.parent
# CSV_PATH = PROJECT_DIR / "Data" / "Cleaned" / "order_items_clean.csv"

# df = pd.read_csv(CSV_PATH)
# print("CSV rows:", len(df))

# conn = None
# cursor = None

# try:
#     # 2. Connect to MySQL
#     conn = mysql.connector.connect(
#         host="localhost",
#         user="ecommerce_app",
#         password="enter password",
#         database="ecommerce360"
#     )

#     print("MySQL connected successfully!")

#     cursor = conn.cursor()

#     # 3. Insert records
#     sql = """
#     INSERT INTO order_items_staging (
#         order_item_id, order_id, product_id, quantity,
#         unit_price, discount_pct, line_total
#     )
#     VALUES (%s, %s, %s, %s, %s, %s, %s)
#     """

#     data = [
#         tuple(None if pd.isna(value) else value for value in row)
#         for row in df.itertuples(index=False, name=None)
#     ]

#     cursor.executemany(sql, data)
#     conn.commit()

#     print("Inserted order items:", cursor.rowcount)

# except Exception as e:
#     if conn and conn.is_connected():
#         conn.rollback()
#     print("ERROR:", e)

# finally:
#     if cursor:
#         cursor.close()

#     if conn and conn.is_connected():
#         conn.close()
#         print("MySQL connection closed.")


# import pandas as pd
# import mysql.connector
# from pathlib import Path

# PROJECT_DIR = Path(__file__).resolve().parent.parent
# CSV_PATH = PROJECT_DIR / "Data" / "Cleaned" / "returns_clean.csv"

# df = pd.read_csv(CSV_PATH)
# print("CSV rows:", len(df))

# conn = None
# cursor = None

# try:
#     conn = mysql.connector.connect(
#         host="localhost",
#         user="ecommerce_app",
#         password="enter password",
#         database="ecommerce360"
#     )

#     print("MySQL connected successfully!")

#     cursor = conn.cursor()

#     sql = """
#     INSERT INTO returns_staging (
#         return_id, order_id, return_date,
#         return_reason, refund_amount, return_status
#     )
#     VALUES (%s, %s, %s, %s, %s, %s)
#     """

#     data = [
#         tuple(None if pd.isna(value) else value for value in row)
#         for row in df.itertuples(index=False, name=None)
#     ]

#     cursor.executemany(sql, data)
#     conn.commit()

#     print("Inserted returns:", cursor.rowcount)

# except Exception as e:
#     if conn and conn.is_connected():
#         conn.rollback()
#     print("ERROR:", e)

# finally:
#     if cursor:
#         cursor.close()

#     if conn and conn.is_connected():
#         conn.close()
#         print("MySQL connection closed.")





