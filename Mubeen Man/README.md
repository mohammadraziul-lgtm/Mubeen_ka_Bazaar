# 🛍️ Mubeen ka Bazaar — Glassmorphism E-Commerce Platform

Welcome to **Mubeen ka Bazaar**, a full-featured, dynamic e-commerce web application inspired by **Flipkart** and upgraded with a **Glassmorphism UI**. Built using **Python** and **Streamlit**, it provides an engaging customer shopping experience and a comprehensive administrative management dashboard.

---

## 🔮 Glassmorphism UI Highlights

- **Aurora Mesh Canvas**: Multi-layer radial mesh gradients with floating ambient light orbs across a deep cosmic indigo background (`#070c18` to `#0c162d`).
- **Frosted Glass Cards**: Built with `backdrop-filter: blur(18px) saturate(190%)`, translucent borders (`rgba(255, 255, 255, 0.14)`), specular top reflection lines, and smooth elevation on hover.
- **Floating Glass Header**: Floating navbar capsule with translucent blur, Flipkart Plus gold badge, and glowing glass cart counter.
- **Glowing Accents & Neon Badges**: Electric cyan prices (`#38bdf8`), emerald discount tags (`#4ade80`), and neon-lit "Mubeen Assured" badges.
- **Modern Typography**: Powered by Google Fonts **Plus Jakarta Sans** and **Outfit** for sleek headers and clean readability.
- **Frosted Glass Controls**: Translucent inputs, sliders, select boxes, and frosted buttons with animated gradient hover states.

---

## ✨ Features at a Glance

### 1. 🛒 Customer Shopping Experience
- **Flipkart Brand Aesthetic & Glass Theme**: Iconic Flipkart Blue & Yellow elements infused with frosted glass elegance.
- **Dynamic Banners & Offers**: Glassmorphic "Big Billion Bazaar Sale" banner with promotional highlights.
- **Category Navigation**: Quick frosted category pills for *Mobiles, Electronics, Fashion, Home & Kitchen, Appliances, and Grocery*.
- **Search & Advanced Filtering**:
  - Instant text search across product names, brands, descriptions, and categories.
  - Price range slider filter (₹100 to ₹1,50,000+).
  - Sorting options: *Popularity, Price: Low to High, Price: High to Low, Customer Rating, Discount, and Newest*.
  - "In Stock Only" toggle.
- **Product Details View**: High-resolution image preview, specifications, delivery estimates, return policies, and instant Buy Now / Add to Cart options.
- **Interactive Shopping Cart**:
  - Live item count in top navigation with glowing badge.
  - Increase / decrease quantity with instant price recalibration.
  - Flipkart-style frosted **Price Details** card with Total MRP, Discounts applied, FREE delivery tag, and total savings calculation.
- **Checkout & Order Placement**:
  - Delivery address form with pincode, phone number, and city.
  - Payment modes: *Cash on Delivery (COD), UPI / Google Pay / PhonePe, Credit / Debit Card, and Net Banking*.
  - Order celebration animations (confetti/balloons) and generated unique tracking Order ID (e.g., `MBZ-20261011...`).
- **📦 Order Tracking**: Customers can look up any past order using their Order ID or phone number to view status (*Placed, Packed, Shipped, Delivered*).

---

### 2. ⚙️ Admin Control Center
- **Store Overview & KPIs**:
  - Total Active Products
  - Total Customer Orders
  - Total Store Revenue (₹)
  - Low Stock Alerts (< 5 units)
  - Interactive distribution charts across product categories
- **➕ Add New Product (with Live Preview)**:
  - Form to specify Title, Category, Brand, MRP, Selling Price, Stock, Rating, Rating Count, Badge, and Description.
  - **Live Customer Preview Card**: Shows how the card looks in real time on the customer store before publishing!
  - Dropdown helper with curated high-resolution e-commerce images (Smartphones, Laptops, Audio, Watches, Sneakers, Appliances, etc.).
- **📋 Manage Inventory**:
  - Full catalog data table with search and sorting.
  - Edit existing product details (prices, stock, descriptions) directly.
  - Delete products with instant database update.
- **🚚 Customer Orders Fulfillment**:
  - View all incoming customer orders with addresses and item breakdown.
  - Update order status (*Placed ➔ Packed ➔ Shipped ➔ Delivered ➔ Cancelled*).

---

### 3. 💾 Dynamic SQLite Persistence
- Powered by a local SQLite database (`bazaar.db`).
- Zero server setup required — automatic schema creation and realistic initial product seeding on first launch.
- Any product added or edited in the Admin panel updates the Customer store immediately.
- Stock automatically decrements when customers place orders.

---

## 📂 Project Structure

```text
Mubeen Man/
├── app.py              # Main Streamlit application (Customer Store & Admin Dashboard)
├── db.py               # SQLite database models, seed data, and CRUD functions
├── styles.py           # Glassmorphism CSS styles, header components, and banners
├── requirements.txt    # Python package dependencies
├── bazaar.db           # SQLite database file (auto-generated)
├── .streamlit/
│   └── config.toml     # Streamlit theme configuration for dark glassmorphism
└── README.md           # Project documentation and guide
```

---

## 🚀 Getting Started & Installation

### Step 1: Navigate to the Directory
```bash
cd "c:\Users\Mohammad Raziul\OneDrive\Desktop\Mubeen Man"
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
Start the Streamlit server:
```bash
streamlit run app.py
```

The application will open in your browser at:
`http://localhost:8501`

---

## 👨‍💻 Created for
**Mubeen ka Bazaar** — Modern Glassmorphism & Flipkart-inspired E-Commerce Platform.
