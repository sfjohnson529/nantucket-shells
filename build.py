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
    CREATE TABLE IF NOT EXISTS colors (
        color_id INTEGER PRIMARY KEY,
        color_name VARCHAR,
        hex_code VARCHAR
    )
""")

con.executemany(
    "INSERT OR IGNORE INTO colors VALUES (?, ?, ?)",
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
products = [
    (
        1,
        "Coastal Garden",
        "Framed artwork",
        "Colorful hand-painted seashells with floral patterns, gold accents, and a striped background.",
        175,
        "Images/coastal_garden.jpeg"
    ),
    (
        2,
        "Ocean Breeze Collection",
        "Framed artwork",
        "Coastal blue and white seashells with intricate patterns and gold accents.",
        250,
        "Images/ocean_breeze_collection.jpeg"
    ),
    (
        3,
        "Pink Sand",
        "Framed artwork",
        "Five hand-painted pink seashells with delicate patterns and gold accents.",
        175,
        "Images/pink_sand.jpeg"
    ),
    (
        4,
        "Sea Glass Collection",
        "Framed artwork",
        "Hand-painted seashells in turquoise, seafoam green, and ocean blue.",
        225,
        "Images/sea_glass_collection.jpeg"
    ),
    (
        5,
        "Golden Tides",
        "Framed artwork",
        "Elegant blue, cream, and gold seashells displayed in a gold frame.",
        250,
        "Images/golden_tides.jpeg"
    )
]

con.executemany("""
    INSERT OR REPLACE INTO products
    VALUES (?, ?, ?, ?, ?, ?)
""", products)

print(con.execute("SELECT * FROM products").fetchall())
product_colors = {
    1: ["pink", "light blue", "navy blue", "green", "gold", "white"],
    2: ["light blue", "navy blue", "white", "gold"],
    3: ["pink", "white", "gold"],
    4: ["turquoise", "light blue", "seafoam green", "white", "gold"],
    5: ["gold", "blue", "cream", "navy blue"]
}

for product_id, color_names in product_colors.items():
    for color_name in color_names:
        result = con.execute("""
            SELECT color_id
            FROM colors
            WHERE color_name = ?
        """, [color_name]).fetchone()

        if result:
            con.execute("""
                INSERT OR IGNORE INTO product_colors
                VALUES (?, ?)
            """, [product_id, result[0]])
        else:
            print("Color not found:", color_name)

print(con.execute("SELECT * FROM product_colors").fetchall())
results = con.execute("""
    SELECT
        p.product_name,
        p.price,
        c.color_name
    FROM products p
    JOIN product_colors pc
        ON p.product_id = pc.product_id
    JOIN colors c
        ON pc.color_id = c.color_id
    WHERE c.color_name = 'pink'
""").fetchall()
con.execute("""
    UPDATE products
    SET price = 175
    WHERE product_id = 1
""")

print(con.execute("""
    SELECT product_name, price
    FROM products
    WHERE product_id = 1
""").fetchall())
con.close()




