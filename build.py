import urllib.request
import duckdb

url = "https://xkcd.com/color/rgb.txt"

with urllib.request.urlopen(url) as response:
    data = response.read().decode("utf-8")

colors = []

for line in data.splitlines():
    if line.startswith("#") or not line.strip():
        continue

    name, hex_code = line.rsplit(None, 1)
    colors.append((len(colors) + 1, name, hex_code))

con = duckdb.connect("nantucket.duckdb")

con.execute("""
    CREATE OR REPLACE TABLE colors (
        color_id INTEGER PRIMARY KEY,
        color_name VARCHAR,
        hex_code VARCHAR
    )
""")

con.executemany(
    "INSERT INTO colors VALUES (?, ?, ?)",
    colors
)

print(con.execute("SELECT * FROM colors LIMIT 10").fetchall())

print("Total colors:", len(colors))
con.execute("""
    CREATE TABLE IF NOT EXISTS products (
        product_id INTEGER PRIMARY KEY,
        product_name VARCHAR,
        artwork_type VARCHAR,
        description VARCHAR,
        price DOUBLE,
        image_url VARCHAR
    )
""")

con.execute("""
    CREATE TABLE IF NOT EXISTS product_colors (
        product_id INTEGER,
        color_id INTEGER,
        PRIMARY KEY (product_id, color_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id),
        FOREIGN KEY (color_id) REFERENCES colors(color_id)
    )
""")


print(con.execute("SHOW TABLES").fetchall())
con.close()


