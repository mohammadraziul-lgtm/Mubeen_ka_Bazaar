import sqlite3
import json
import os
from datetime import datetime

DB_FILE = os.path.join(os.path.dirname(__file__), "bazaar.db")

def get_connection():
    conn = sqlite3.connect(DB_FILE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Create Products table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            brand TEXT NOT NULL,
            mrp REAL NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 10,
            rating REAL DEFAULT 4.2,
            rating_count INTEGER DEFAULT 120,
            image_url TEXT NOT NULL,
            description TEXT NOT NULL,
            badge TEXT DEFAULT 'Mubeen Assured',
            is_active INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # Create Orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id TEXT UNIQUE NOT NULL,
            customer_name TEXT NOT NULL,
            customer_phone TEXT NOT NULL,
            customer_email TEXT,
            delivery_address TEXT NOT NULL,
            city TEXT NOT NULL,
            pincode TEXT NOT NULL,
            payment_method TEXT NOT NULL,
            total_amount REAL NOT NULL,
            status TEXT DEFAULT 'Placed',
            items_json TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()

    # Check if products exist, otherwise seed
    cursor.execute("SELECT COUNT(*) FROM products")
    count = cursor.fetchone()[0]
    if count == 0:
        seed_initial_products(conn)

    conn.close()

def seed_initial_products(conn=None):
    close_at_end = False
    if conn is None:
        conn = get_connection()
        close_at_end = True

    cursor = conn.cursor()

    initial_products = [
        # Mobiles
        (
            "Apple iPhone 15 (Blue, 128 GB)",
            "Mobiles",
            "Apple",
            79900.0,
            65999.0,
            15,
            4.7,
            12450,
            "https://images.unsplash.com/photo-1695048133142-1a20484d2569?w=600&auto=format&fit=crop&q=80",
            "A16 Bionic chip, Dynamic Island, 48MP main camera with 2x Telephoto, USB-C connector, and all-day battery life with sleek matte finish.",
            "Top Seller"
        ),
        (
            "Samsung Galaxy S24 Ultra 5G (Titanium Gray, 256 GB)",
            "Mobiles",
            "Samsung",
            129999.0,
            114999.0,
            10,
            4.8,
            8920,
            "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=600&auto=format&fit=crop&q=80",
            "Galaxy AI is here. 200MP Quad Telephoto camera with 100x Space Zoom, Snapdragon 8 Gen 3, titanium exterior, built-in S-Pen.",
            "Mubeen Assured"
        ),
        (
            "OnePlus 12 5G (Silky Black, 256 GB)",
            "Mobiles",
            "OnePlus",
            64999.0,
            56999.0,
            20,
            4.5,
            4300,
            "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600&auto=format&fit=crop&q=80",
            "Snapdragon 8 Gen 3, 5400 mAh Battery with 100W SuperVOOC charging, 4th Gen Hasselblad Camera system, 2K 120Hz ProXDR display.",
            "Deal of the Day"
        ),
        # Electronics
        (
            "Sony WH-1000XM5 Wireless Active Noise Cancelling Headphones",
            "Electronics",
            "Sony",
            34990.0,
            26990.0,
            25,
            4.6,
            7600,
            "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&auto=format&fit=crop&q=80",
            "Industry-leading noise cancellation with 8 microphones, 30-hour battery life, ultra-comfortable lightweight design, crystal clear hands-free calling.",
            "Mubeen Assured"
        ),
        (
            "Apple MacBook Air M2 (8GB RAM, 256GB SSD, Midnight)",
            "Electronics",
            "Apple",
            99900.0,
            84990.0,
            12,
            4.8,
            5430,
            "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&auto=format&fit=crop&q=80",
            "13.6-inch Liquid Retina Display, Apple M2 chip, 1080p FaceTime HD camera, MagSafe 3 charging port, silent fanless design.",
            "Top Seller"
        ),
        (
            "boAt Stone 1800 90W Bluetooth Party Speaker with RGB LEDs",
            "Electronics",
            "boAt",
            12990.0,
            5999.0,
            40,
            4.3,
            15600,
            "https://images.unsplash.com/photo-1545454675-3531b543be5d?w=600&auto=format&fit=crop&q=80",
            "90W RMS immersive stereo sound, dynamic dynamic party lights, IPX6 water resistance, karaoke mic input, up to 10 hours playback.",
            "Hot Deal"
        ),
        # Fashion
        (
            "Levi's Men Slim Fit Washed Denim Jacket",
            "Fashion",
            "Levi's",
            4999.0,
            2499.0,
            35,
            4.4,
            2890,
            "https://images.unsplash.com/photo-1576995853123-5a10305d93c0?w=600&auto=format&fit=crop&q=80",
            "Authentic 100% Cotton trucker denim jacket with front button closure, point collar, and signature dual chest flap pockets.",
            "Mubeen Assured"
        ),
        (
            "Nike Air Max 270 Men Running & Lifestyle Shoes",
            "Fashion",
            "Nike",
            13995.0,
            8995.0,
            18,
            4.6,
            6700,
            "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&auto=format&fit=crop&q=80",
            "Large Max Air unit in the heel delivers responsive cushioning, lightweight breathable mesh upper, rubber outsole for durable traction.",
            "Trending"
        ),
        (
            "Fossil Grant Chronograph Black Dial Leather Watch",
            "Fashion",
            "Fossil",
            11995.0,
            6499.0,
            22,
            4.5,
            3450,
            "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=600&auto=format&fit=crop&q=80",
            "Classic Roman numeral hour markers, genuine rich brown leather strap, 50m water resistance, stainless steel casing with mineral crystal.",
            "Mubeen Assured"
        ),
        # Home & Kitchen
        (
            "Philips Digital Air Fryer with Rapid Air Technology (4.1L)",
            "Home & Kitchen",
            "Philips",
            10995.0,
            6999.0,
            14,
            4.5,
            8300,
            "https://images.unsplash.com/photo-1584269600519-112d071b35e6?w=600&auto=format&fit=crop&q=80",
            "Fry with up to 90% less fat, 7 pre-set touch screen cooking programs, keep warm function, dishwasher-safe quick clean basket.",
            "Mubeen Assured"
        ),
        (
            "Prestige Iris 750 Watt Mixer Grinder with 4 Jars",
            "Home & Kitchen",
            "Prestige",
            4295.0,
            2899.0,
            30,
            4.2,
            11200,
            "https://images.unsplash.com/photo-1574269909862-7e1d70bb8078?w=600&auto=format&fit=crop&q=80",
            "Heavy-duty 750W copper motor, 3 stainless steel multipurpose jars plus 1 transparent juicer jar, safety overload protection.",
            "Best Value"
        ),
        # Appliances
        (
            "Dyson V8 Absolute Cord-Free Vacuum Cleaner",
            "Appliances",
            "Dyson",
            39900.0,
            29900.0,
            8,
            4.7,
            1820,
            "https://images.unsplash.com/photo-1558317374-067fb5f30001?w=600&auto=format&fit=crop&q=80",
            "Powerful suction for whole-home cleaning, engineered for homes with pets, up to 40 minutes fade-free power, advanced filtration captures 99.99% particles.",
            "Premium Pick"
        ),
        # Grocery
        (
            "Tata Tea Gold Premium Assam & Long Leaves (1 kg)",
            "Grocery",
            "Tata Tea",
            650.0,
            499.0,
            100,
            4.6,
            24500,
            "https://images.unsplash.com/photo-1576092768241-dec231879fc3?w=600&auto=format&fit=crop&q=80",
            "Exquisite blend of rich Assam CTC teas gently rolled with long leaves for unbeatable aroma and rich taste in every cup.",
            "Mubeen Assured"
        ),
        (
            "Happilo 100% Natural California Almonds (1 kg Value Pack)",
            "Grocery",
            "Happilo",
            1200.0,
            749.0,
            80,
            4.5,
            18300,
            "https://images.unsplash.com/photo-1508061257974-8383823522f8?w=600&auto=format&fit=crop&q=80",
            "Raw, crunchy, and packed with plant protein, dietary fiber, vitamin E, and essential healthy fats. Zero cholesterol and gluten free.",
            "Deal of the Day"
        )
    ]

    for p in initial_products:
        cursor.execute("""
            INSERT INTO products (name, category, brand, mrp, price, stock, rating, rating_count, image_url, description, badge)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, p)

    conn.commit()
    if close_at_end:
        conn.close()

# CRUD Operations for Products
def get_all_products(category=None, search=None, sort_by="popularity", min_price=0, max_price=1000000, in_stock_only=False):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM products WHERE is_active = 1"
    params = []

    if category and category != "All Categories":
        query += " AND category = ?"
        params.append(category)

    if search:
        search_term = f"%{search.strip()}%"
        query += " AND (name LIKE ? OR brand LIKE ? OR description LIKE ? OR category LIKE ?)"
        params.extend([search_term, search_term, search_term, search_term])

    query += " AND price >= ? AND price <= ?"
    params.extend([min_price, max_price])

    if in_stock_only:
        query += " AND stock > 0"

    # Sorting
    if sort_by == "Price: Low to High":
        query += " ORDER BY price ASC"
    elif sort_by == "Price: High to Low":
        query += " ORDER BY price DESC"
    elif sort_by == "Customer Rating":
        query += " ORDER BY rating DESC"
    elif sort_by == "Newest First":
        query += " ORDER BY id DESC"
    elif sort_by == "Discount":
        query += " ORDER BY ((mrp - price) / mrp) DESC"
    else: # popularity / default
        query += " ORDER BY rating_count DESC"

    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_product_by_id(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def get_all_categories():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT category FROM products WHERE is_active = 1 ORDER BY category ASC")
    rows = cursor.fetchall()
    conn.close()
    return [row["category"] for row in rows]

def add_product(name, category, brand, mrp, price, stock, rating, rating_count, image_url, description, badge="Mubeen Assured"):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO products (name, category, brand, mrp, price, stock, rating, rating_count, image_url, description, badge)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, category, brand, float(mrp), float(price), int(stock), float(rating), int(rating_count), image_url, description, badge))
    new_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return new_id

def update_product(product_id, name, category, brand, mrp, price, stock, rating, rating_count, image_url, description, badge):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE products
        SET name = ?, category = ?, brand = ?, mrp = ?, price = ?, stock = ?, rating = ?, rating_count = ?, image_url = ?, description = ?, badge = ?
        WHERE id = ?
    """, (name, category, brand, float(mrp), float(price), int(stock), float(rating), int(rating_count), image_url, description, badge, product_id))
    conn.commit()
    conn.close()
    return True

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    # Soft delete by setting is_active = 0 or hard delete
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
    return True

def update_product_stock(product_id, new_stock):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE products SET stock = ? WHERE id = ?", (int(new_stock), product_id))
    conn.commit()
    conn.close()
    return True

# Orders Operations
def create_order(customer_name, customer_phone, customer_email, delivery_address, city, pincode, payment_method, total_amount, cart_items):
    conn = get_connection()
    cursor = conn.cursor()
    
    order_id = f"MBZ-{datetime.now().strftime('%Y%m%d%H%M%S')}-{int(datetime.now().microsecond / 1000)}"
    items_json = json.dumps(cart_items)

    cursor.execute("""
        INSERT INTO orders (order_id, customer_name, customer_phone, customer_email, delivery_address, city, pincode, payment_method, total_amount, items_json)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (order_id, customer_name, customer_phone, customer_email, delivery_address, city, pincode, payment_method, float(total_amount), items_json))
    
    # Deduct stock for each item
    for item in cart_items:
        pid = item.get("id")
        qty = item.get("quantity", 1)
        cursor.execute("UPDATE products SET stock = MAX(0, stock - ?) WHERE id = ?", (qty, pid))

    conn.commit()
    conn.close()
    return order_id

def get_all_orders():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    orders = []
    for row in rows:
        order = dict(row)
        try:
            order["items"] = json.loads(order["items_json"])
        except Exception:
            order["items"] = []
        orders.append(order)
    return orders

def update_order_status(order_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE orders SET status = ? WHERE order_id = ?", (new_status, order_id))
    conn.commit()
    conn.close()
    return True

# Admin Metrics
def get_dashboard_metrics():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM products WHERE is_active = 1")
    total_products = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*), COALESCE(SUM(total_amount), 0) FROM orders")
    order_stats = cursor.fetchone()
    total_orders = order_stats[0]
    total_revenue = order_stats[1]

    cursor.execute("SELECT COUNT(*) FROM products WHERE is_active = 1 AND stock < 5")
    low_stock = cursor.fetchone()[0]

    # Category count breakdown
    cursor.execute("SELECT category, COUNT(*) as count FROM products WHERE is_active = 1 GROUP BY category")
    category_counts = [dict(row) for row in cursor.fetchall()]

    conn.close()
    return {
        "total_products": total_products,
        "total_orders": total_orders,
        "total_revenue": total_revenue,
        "low_stock": low_stock,
        "category_counts": category_counts
    }
