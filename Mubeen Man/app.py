import streamlit as st
import pandas as pd
from datetime import datetime
import json
import db
import styles

# Page Configuration
st.set_page_config(
    page_title="Mubeen ka Bazaar | Glassmorphism E-Commerce",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject custom Glassmorphic CSS
st.markdown(styles.CUSTOM_CSS, unsafe_allow_html=True)

# Initialize Database
db.init_db()

# Initialize Session State
if "cart" not in st.session_state:
    st.session_state.cart = []
if "selected_product_id" not in st.session_state:
    st.session_state.selected_product_id = None
if "admin_logged_in" not in st.session_state:
    st.session_state.admin_logged_in = False
if "placed_order_id" not in st.session_state:
    st.session_state.placed_order_id = None
if "selected_category" not in st.session_state:
    st.session_state.selected_category = "All Categories"
if "toast_msg" not in st.session_state:
    st.session_state.toast_msg = None

# Show toast if set
if st.session_state.toast_msg:
    try:
        st.toast(st.session_state.toast_msg, icon="✅")
    except Exception:
        pass
    st.session_state.toast_msg = None

# Cart Helper Functions
def add_to_cart(product, quantity=1):
    for item in st.session_state.cart:
        if item["id"] == product["id"]:
            item["quantity"] += quantity
            st.session_state.toast_msg = f"Updated '{product['name'][:25]}...' in cart!"
            return
    st.session_state.cart.append({
        "id": product["id"],
        "name": product["name"],
        "brand": product["brand"],
        "price": product["price"],
        "mrp": product["mrp"],
        "image_url": product["image_url"],
        "quantity": quantity
    })
    st.session_state.toast_msg = f"Added '{product['name'][:25]}...' to cart!"

def get_cart_count():
    return sum(item["quantity"] for item in st.session_state.cart)

def get_cart_totals():
    total_mrp = sum(item["mrp"] * item["quantity"] for item in st.session_state.cart)
    total_price = sum(item["price"] * item["quantity"] for item in st.session_state.cart)
    total_discount = total_mrp - total_price
    return total_mrp, total_price, total_discount

# ================= SIDEBAR NAVIGATION =================
with st.sidebar:
    st.markdown("""
        <div style="text-align: center; padding: 16px 12px; margin-bottom: 20px; background: rgba(255, 255, 255, 0.05); backdrop-filter: blur(16px); border-radius: 16px; border: 1px solid rgba(255, 255, 255, 0.12); box-shadow: 0 8px 24px rgba(0,0,0,0.25);">
            <h2 style="font-family: 'Outfit', sans-serif; background: linear-gradient(90deg, #ffffff 0%, #60a5fa 60%, #ffe500 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; margin: 0; font-style: italic; font-weight: 900; font-size: 22px;">Mubeen ka Bazaar</h2>
            <p style="color: #fbbf24; font-size: 11px; font-weight: 800; margin: 4px 0 0 0; letter-spacing: 0.6px; text-transform: uppercase;">✨ Glassmorphic Mega Mall</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    nav_mode = st.radio(
        "Select Portal:",
        ["🛍️ Customer Store", "⚙️ Admin Dashboard"],
        index=0,
        label_visibility="collapsed"
    )

    st.markdown("---")
    
    if nav_mode == "🛍️ Customer Store":
        customer_page = st.radio(
            "Customer Menu:",
            ["🏠 Browse & Shop", f"🛒 Shopping Cart ({get_cart_count()})", "📦 Track Orders"],
            index=0
        )
    else:
        customer_page = None
        admin_tab = st.radio(
            "Admin Menu:",
            ["📊 Dashboard Overview", "➕ Add New Product", "📋 Manage Inventory", "🚚 Customer Orders"],
            index=0
        )

    st.markdown("---")
    # Quick contact/info footer
    st.markdown("""
        <div style="font-size: 12px; color: #94a3b8; text-align: center; background: rgba(255, 255, 255, 0.03); padding: 14px; border-radius: 14px; border: 1px solid rgba(255, 255, 255, 0.08);">
            <p style="margin: 0; font-weight: 700; color: #f8fafc;">Mubeen ka Bazaar v2.0</p>
            <p style="margin: 3px 0 6px 0; color: #38bdf8; font-size: 11px;">Frosted Glassmorphism Edition</p>
            <p style="margin: 0; font-size: 11px; color: #64748b;">100% Genuine • 7 Days Return Policy</p>
        </div>
    """, unsafe_allow_html=True)


# ================= CUSTOMER STORE =================
if nav_mode == "🛍️ Customer Store":
    # Top Glass Header
    st.markdown(styles.get_fk_header_html(get_cart_count()), unsafe_allow_html=True)

    # 1. BROWSE & SHOP
    if customer_page == "🏠 Browse & Shop":
        # Aurora Glass Banner
        st.markdown(styles.get_banner_html(), unsafe_allow_html=True)

        # Category Bar
        categories = ["All Categories"] + db.get_all_categories()
        
        # Category Selector Chips
        cat_cols = st.columns(len(categories) if len(categories) <= 8 else 8)
        for idx, cat in enumerate(categories[:8]):
            col = cat_cols[idx % 8]
            btn_label = f"✨ {cat}" if cat == "All Categories" else cat
            if col.button(btn_label, key=f"cat_btn_{cat}", use_container_width=True):
                st.session_state.selected_category = cat
                st.rerun()

        st.markdown("<br>", unsafe_allow_html=True)

        # Search and Filters Bar
        f_col1, f_col2, f_col3, f_col4 = st.columns([3, 2, 2, 1.5])
        
        with f_col1:
            search_query = st.text_input("🔍 Search for products, brands and more", placeholder="e.g. iPhone, Sony, Nike, Tea, Air Fryer...", key="search_input")
        
        with f_col2:
            current_cat_idx = categories.index(st.session_state.selected_category) if st.session_state.selected_category in categories else 0
            selected_cat = st.selectbox("Category Filter", categories, index=current_cat_idx, key="cat_select")
            if selected_cat != st.session_state.selected_category:
                st.session_state.selected_category = selected_cat
        
        with f_col3:
            sort_by = st.selectbox(
                "Sort By",
                ["Popularity", "Price: Low to High", "Price: High to Low", "Customer Rating", "Discount", "Newest First"]
            )
        
        with f_col4:
            in_stock_only = st.checkbox("In Stock Only", value=False)

        # Price range filter in expander
        with st.expander("💰 Filter by Price Range"):
            price_range = st.slider("Select Price Range (₹)", min_value=100, max_value=150000, value=(100, 150000), step=500)

        # Fetch products from database
        products = db.get_all_products(
            category=st.session_state.selected_category,
            search=search_query,
            sort_by=sort_by,
            min_price=price_range[0],
            max_price=price_range[1],
            in_stock_only=in_stock_only
        )

        st.markdown(f"<div style='margin: 15px 0 10px 0; font-size: 14px; font-weight: 600; color: #94a3b8;'>Showing <b style=\"color: #f8fafc;\">{len(products)}</b> items in <i style=\"color: #38bdf8;\">{st.session_state.selected_category}</i></div>", unsafe_allow_html=True)

        # Check if single product view modal / drawer is active
        if st.session_state.selected_product_id:
            p_detail = db.get_product_by_id(st.session_state.selected_product_id)
            if p_detail:
                with st.container():
                    st.markdown("""
                        <div class="glass-container" style="margin-bottom: 25px;">
                    """, unsafe_allow_html=True)
                    
                    d_col1, d_col2 = st.columns([1.5, 2.5])
                    with d_col1:
                        st.image(p_detail["image_url"], use_container_width=True)
                        st.markdown(f"""
                            <div style="text-align: center; margin-top: 10px;">
                                <span class="assured-badge">Mubeen <span>Assured ✓</span></span>
                            </div>
                        """, unsafe_allow_html=True)
                    
                    with d_col2:
                        st.markdown(f"### {p_detail['name']}")
                        st.markdown(f"**Brand:** `{p_detail['brand']}` | **Category:** `{p_detail['category']}`")
                        
                        st.markdown(f"""
                            <div style="margin: 10px 0;">
                                <span class="rating-badge">{p_detail['rating']} ★</span>
                                <span class="rating-count">({p_detail['rating_count']:,} Ratings & Reviews)</span>
                            </div>
                        """, unsafe_allow_html=True)

                        discount_pct = int(((p_detail['mrp'] - p_detail['price']) / p_detail['mrp']) * 100) if p_detail['mrp'] > p_detail['price'] else 0
                        st.markdown(f"""
                            <div class="price-row" style="margin: 15px 0;">
                                <span class="current-price" style="font-size: 28px;">₹{p_detail['price']:,.0f}</span>
                                <span class="mrp-price" style="font-size: 16px;">₹{p_detail['mrp']:,.0f}</span>
                                <span class="discount-percentage" style="font-size: 16px;">{discount_pct}% off</span>
                            </div>
                        """, unsafe_allow_html=True)

                        st.info(f"**Available Stock:** {p_detail['stock']} units")
                        st.write(p_detail['description'])

                        st.markdown("""
                            <div style="background: rgba(255, 255, 255, 0.05); backdrop-filter: blur(10px); border: 1px solid rgba(255, 255, 255, 0.1); padding: 14px; border-radius: 12px; font-size: 13px; margin: 15px 0; color: #cbd5e1;">
                                🚚 <b>FREE Delivery</b> within 2-4 business days<br>
                                🔄 <b>7 Days Replacement Policy</b><br>
                                💵 <b>Cash on Delivery</b> available
                            </div>
                        """, unsafe_allow_html=True)

                        act_col1, act_col2, act_col3 = st.columns([1.5, 1.5, 1])
                        with act_col1:
                            if st.button("🛒 ADD TO CART", key="detail_add_cart", use_container_width=True):
                                add_to_cart(p_detail)
                                st.rerun()
                        with act_col2:
                            if st.button("⚡ BUY NOW", key="detail_buy_now", type="primary", use_container_width=True):
                                add_to_cart(p_detail)
                                st.session_state.selected_product_id = None
                                # Navigate to cart
                                st.rerun()
                        with act_col3:
                            if st.button("✕ Close", key="detail_close", use_container_width=True):
                                st.session_state.selected_product_id = None
                                st.rerun()

                    st.markdown("</div>", unsafe_allow_html=True)

        # Products Grid Display
        if not products:
            st.warning("No products found matching your search and filter criteria. Try adjusting your query or category!")
        else:
            cols_per_row = 3
            for row_idx in range(0, len(products), cols_per_row):
                row_items = products[row_idx:row_idx + cols_per_row]
                grid_cols = st.columns(cols_per_row)
                
                for col_idx, product in enumerate(row_items):
                    with grid_cols[col_idx]:
                        discount_pct = int(((product['mrp'] - product['price']) / product['mrp']) * 100) if product['mrp'] > product['price'] else 0
                        badge_label = product.get('badge', 'Mubeen Assured')
                        
                        # Product Glass Card Box
                        st.markdown(f"""
                            <div class="product-card">
                                <div>
                                    <span class="product-badge">{badge_label}</span>
                                    <div class="product-img-box">
                                        <img src="{product['image_url']}" alt="{product['name']}" loading="lazy"/>
                                    </div>
                                    <div class="product-brand">{product['brand']}</div>
                                    <div class="product-title" title="{product['name']}">{product['name']}</div>
                                    <div style="margin: 8px 0;">
                                        <span class="rating-badge">{product['rating']} ★</span>
                                        <span class="rating-count">({product['rating_count']:,})</span>
                                        <span class="assured-badge" style="float: right;">Assured <span>✓</span></span>
                                    </div>
                                    <div class="price-row">
                                        <span class="current-price">₹{product['price']:,.0f}</span>
                                        <span class="mrp-price">₹{product['mrp']:,.0f}</span>
                                        <span class="discount-percentage">{discount_pct}% off</span>
                                    </div>
                                    <div class="free-delivery-tag">⚡ Free delivery</div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)

                        # Action Buttons beneath the card
                        b_col1, b_col2 = st.columns([1, 1])
                        with b_col1:
                            if st.button("👁️ View Details", key=f"view_{product['id']}", use_container_width=True):
                                st.session_state.selected_product_id = product['id']
                                st.rerun()
                        with b_col2:
                            if product['stock'] > 0:
                                if st.button("🛒 Add to Cart", key=f"cart_{product['id']}", use_container_width=True):
                                    add_to_cart(product)
                                    st.rerun()
                            else:
                                st.button("Out of Stock", key=f"oos_{product['id']}", disabled=True, use_container_width=True)
                        
                        st.markdown("<div style='margin-bottom: 25px;'></div>", unsafe_allow_html=True)

    # 2. SHOPPING CART & CHECKOUT
    elif customer_page == f"🛒 Shopping Cart ({get_cart_count()})":
        st.markdown("## 🛒 Shopping Cart")
        
        if not st.session_state.cart:
            st.info("Your Shopping Cart is empty! Explore our amazing products and add them to your cart.")
            if st.button("🛍️ Start Shopping Now", type="primary"):
                st.session_state.selected_category = "All Categories"
                st.rerun()
        else:
            cart_col1, cart_col2 = st.columns([2, 1.2])

            with cart_col1:
                st.markdown(f"#### Items in Cart ({get_cart_count()})")
                for idx, item in enumerate(st.session_state.cart):
                    with st.container():
                        st.markdown("""
                            <div class="glass-container" style="padding: 18px; margin-bottom: 14px;">
                        """, unsafe_allow_html=True)

                        i_col1, i_col2, i_col3 = st.columns([1, 2.5, 1.2])
                        with i_col1:
                            st.image(item["image_url"], width=90)
                        with i_col2:
                            st.markdown(f"**{item['name']}**")
                            st.caption(f"Brand: {item['brand']}")
                            discount_pct = int(((item['mrp'] - item['price']) / item['mrp']) * 100) if item['mrp'] > item['price'] else 0
                            st.markdown(f"""
                                <div style="display: flex; gap: 8px; align-items: baseline; margin-top: 6px;">
                                    <span style="font-size: 19px; font-weight: 900; color: #38bdf8;">₹{item['price']:,.0f}</span>
                                    <span style="font-size: 13px; color: #64748b; text-decoration: line-through;">₹{item['mrp']:,.0f}</span>
                                    <span style="font-size: 13px; color: #4ade80; font-weight: 800;">{discount_pct}% off</span>
                                </div>
                            """, unsafe_allow_html=True)
                        with i_col3:
                            qty_col1, qty_col2 = st.columns(2)
                            with qty_col1:
                                if st.button("➖", key=f"dec_{item['id']}_{idx}"):
                                    if item["quantity"] > 1:
                                        item["quantity"] -= 1
                                    else:
                                        st.session_state.cart.pop(idx)
                                    st.rerun()
                            with qty_col2:
                                if st.button("➕", key=f"inc_{item['id']}_{idx}"):
                                    item["quantity"] += 1
                                    st.rerun()
                            st.markdown(f"<div style='text-align: center; font-weight: 800; color: #f8fafc; margin: 4px 0;'>Qty: {item['quantity']}</div>", unsafe_allow_html=True)
                            if st.button("🗑️ Remove", key=f"rm_{item['id']}_{idx}", use_container_width=True):
                                st.session_state.cart.pop(idx)
                                st.rerun()

                        st.markdown("</div>", unsafe_allow_html=True)

                if st.button("🗑️ Clear Entire Cart"):
                    st.session_state.cart = []
                    st.rerun()

            with cart_col2:
                total_mrp, total_price, total_discount = get_cart_totals()

                st.markdown(f"""
                    <div class="price-details-card">
                        <div class="price-details-title">Price Details</div>
                        <div class="price-breakdown-row">
                            <span>Price ({get_cart_count()} items)</span>
                            <span>₹{total_mrp:,.0f}</span>
                        </div>
                        <div class="price-breakdown-row">
                            <span>Discount</span>
                            <span style="color: #4ade80; font-weight: 700;">- ₹{total_discount:,.0f}</span>
                        </div>
                        <div class="price-breakdown-row">
                            <span>Delivery Charges</span>
                            <span style="color: #4ade80; font-weight: 800;">FREE</span>
                        </div>
                        <div class="price-breakdown-total">
                            <span>Total Amount</span>
                            <span>₹{total_price:,.0f}</span>
                        </div>
                        <div class="savings-banner">
                            🎉 You will save ₹{total_discount:,.0f} on this order!
                        </div>
                    </div>
                """, unsafe_allow_html=True)

                st.markdown("<br>", unsafe_allow_html=True)
                
                # Checkout Accordion / Form
                with st.expander("📝 Enter Delivery & Payment Details to Place Order", expanded=True):
                    with st.form("checkout_form"):
                        st.markdown("##### 📍 Delivery Information")
                        c_name = st.text_input("Full Name *", placeholder="Mohammad Raziul")
                        c_phone = st.text_input("10-Digit Mobile Number *", placeholder="9876543210")
                        c_email = st.text_input("Email Address", placeholder="user@example.com")
                        c_address = st.text_area("Delivery Address (House No, Street, Landmark) *", placeholder="Flat 402, Sunshine Apartments, MG Road")
                        
                        addr_col1, addr_col2 = st.columns(2)
                        with addr_col1:
                            c_city = st.text_input("City / District *", placeholder="Mumbai")
                        with addr_col2:
                            c_pincode = st.text_input("6-Digit Pincode *", placeholder="400001")

                        st.markdown("##### 💳 Payment Method")
                        payment_method = st.radio(
                            "Select Payment Mode:",
                            ["💵 Cash on Delivery (COD)", "📱 UPI / Google Pay / PhonePe", "💳 Credit / Debit Card", "🏦 Net Banking"],
                            index=0
                        )

                        submitted = st.form_submit_button("🚀 PLACE ORDER NOW", type="primary", use_container_width=True)
                        
                        if submitted:
                            if not c_name or not c_phone or not c_address or not c_city or not c_pincode:
                                st.error("Please fill in all required delivery fields (*) to place your order.")
                            else:
                                new_order_id = db.create_order(
                                    customer_name=c_name,
                                    customer_phone=c_phone,
                                    customer_email=c_email,
                                    delivery_address=c_address,
                                    city=c_city,
                                    pincode=c_pincode,
                                    payment_method=payment_method,
                                    total_amount=total_price,
                                    cart_items=st.session_state.cart
                                )
                                st.session_state.placed_order_id = new_order_id
                                st.session_state.cart = []
                                st.balloons()
                                st.rerun()

            if st.session_state.placed_order_id:
                st.success(f"🎉 Order placed successfully! Your Order ID is **{st.session_state.placed_order_id}**")
                st.info("You can track your order status anytime under the '📦 Track Orders' tab.")

    # 3. TRACK ORDERS
    elif customer_page == "📦 Track Orders":
        st.markdown("## 📦 Track Your Orders")
        
        all_orders = db.get_all_orders()
        search_oid = st.text_input("🔍 Search by Order ID or Phone Number", placeholder="e.g. MBZ-2026... or 9876543210")

        if search_oid:
            filtered_orders = [o for o in all_orders if search_oid.lower() in o["order_id"].lower() or search_oid in str(o.get("customer_phone", ""))]
        else:
            filtered_orders = all_orders

        if not filtered_orders:
            st.info("No orders found. Once you place an order, it will appear here!")
        else:
            for ord_data in filtered_orders:
                status_class = f"status-{ord_data['status'].lower()}"
                
                with st.expander(f"📦 Order #{ord_data['order_id']} | ₹{ord_data['total_amount']:,.0f} | Status: {ord_data['status']}", expanded=True):
                    o_c1, o_c2 = st.columns([2, 1])
                    with o_c1:
                        st.markdown(f"**Customer:** {ord_data['customer_name']} ({ord_data['customer_phone']})")
                        st.markdown(f"**Address:** {ord_data['delivery_address']}, {ord_data['city']} - {ord_data['pincode']}")
                        st.markdown(f"**Payment:** `{ord_data['payment_method']}`")
                        st.markdown(f"**Placed At:** `{ord_data['created_at']}`")
                        
                        st.markdown("##### Ordered Items:")
                        for it in ord_data.get("items", []):
                            st.write(f"- **{it['name']}** × {it['quantity']} = ₹{(it['price'] * it['quantity']):,.0f}")

                    with o_c2:
                        st.markdown(f"""
                            <div class="glass-container" style="padding: 18px; text-align: center;">
                                <div style="font-size: 12px; color: #94a3b8; text-transform: uppercase; font-weight: 700; letter-spacing: 0.5px;">Order Status</div>
                                <div style="margin: 10px 0;">
                                    <span class="{status_class}" style="font-size: 14px;">{ord_data['status']}</span>
                                </div>
                                <div style="font-size: 24px; font-weight: 900; color: #38bdf8; text-shadow: 0 0 15px rgba(56, 189, 248, 0.3);">
                                    ₹{ord_data['total_amount']:,.0f}
                                </div>
                            </div>
                        """, unsafe_allow_html=True)


# ================= ADMIN DASHBOARD =================
elif nav_mode == "⚙️ Admin Dashboard":
    st.markdown("""
        <div class="glass-container" style="background: linear-gradient(135deg, rgba(30, 58, 138, 0.5) 0%, rgba(40, 116, 240, 0.35) 100%); margin-bottom: 24px;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h2 style="margin: 0; font-size: 24px; font-weight: 900; font-family: 'Outfit', sans-serif;">⚙️ Mubeen ka Bazaar — Admin Control Center</h2>
                    <p style="margin: 4px 0 0 0; color: #cbd5e1; font-size: 13px;">Manage store products, live inventory, sales metrics, and fulfill customer orders in real-time.</p>
                </div>
                <div style="background: rgba(255, 255, 255, 0.12); backdrop-filter: blur(8px); border: 1px solid rgba(255, 255, 255, 0.2); padding: 8px 18px; border-radius: 10px; font-weight: 800; font-size: 13px; color: #ffffff;">
                    🛡️ Administrator
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # 1. OVERVIEW & KPIS
    if admin_tab == "📊 Dashboard Overview":
        metrics = db.get_dashboard_metrics()
        
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        with kpi1:
            st.markdown(f"""
                <div class="admin-card">
                    <div class="admin-card-label">Total Active Products</div>
                    <div class="admin-card-val">{metrics['total_products']}</div>
                </div>
            """, unsafe_allow_html=True)
        with kpi2:
            st.markdown(f"""
                <div class="admin-card">
                    <div class="admin-card-label">Total Orders Placed</div>
                    <div class="admin-card-val">{metrics['total_orders']}</div>
                </div>
            """, unsafe_allow_html=True)
        with kpi3:
            st.markdown(f"""
                <div class="admin-card">
                    <div class="admin-card-label">Total Store Revenue</div>
                    <div class="admin-card-val">₹{metrics['total_revenue']:,.0f}</div>
                </div>
            """, unsafe_allow_html=True)
        with kpi4:
            st.markdown(f"""
                <div class="admin-card">
                    <div class="admin-card-label">Low Stock Alerts (< 5)</div>
                    <div class="admin-card-val" style="color: {'#f87171' if metrics['low_stock'] > 0 else '#4ade80'};">{metrics['low_stock']}</div>
                </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Category Breakdown Charts
        chart_c1, chart_c2 = st.columns([1.5, 1])
        with chart_c1:
            st.markdown("#### 📊 Products per Category")
            if metrics["category_counts"]:
                df_cat = pd.DataFrame(metrics["category_counts"])
                st.bar_chart(df_cat.set_index("category")["count"], color="#38bdf8")
            else:
                st.info("No categories to display.")
        
        with chart_c2:
            st.markdown("#### ⚡ Quick Actions")
            st.write("Easily expand the store by adding more trending items or managing customer orders.")
            st.button("➕ Go to Add Product", on_click=lambda: None)
            st.button("🚚 Go to Order Fulfillments", on_click=lambda: None)

    # 2. ADD PRODUCT
    elif admin_tab == "➕ Add New Product":
        st.markdown("### ➕ Add New Product to Mubeen ka Bazaar")
        st.caption("Fill in the product details below. Changes are saved dynamically into the database and immediately appear on the customer page!")

        form_c1, form_c2 = st.columns([1.6, 1.4])

        with form_c1:
            with st.form("add_product_form", clear_on_submit=False):
                p_name = st.text_input("Product Title *", placeholder="e.g. Sony WH-1000XM5 Wireless Headphones")
                
                cat_choices = db.get_all_categories() + ["+ Custom Category"]
                p_cat_selected = st.selectbox("Category *", cat_choices)
                if p_cat_selected == "+ Custom Category":
                    p_cat = st.text_input("Enter New Category Name *", placeholder="e.g. Sports & Fitness")
                else:
                    p_cat = p_cat_selected

                p_brand = st.text_input("Brand Name *", placeholder="e.g. Sony, Apple, Nike")

                col_p1, col_p2 = st.columns(2)
                with col_p1:
                    p_mrp = st.number_input("Maximum Retail Price (MRP in ₹) *", min_value=1.0, value=2999.0, step=50.0)
                with col_p2:
                    p_price = st.number_input("Selling Price (Offer Price in ₹) *", min_value=1.0, value=1999.0, step=50.0)

                col_s1, col_s2, col_s3 = st.columns(3)
                with col_s1:
                    p_stock = st.number_input("Initial Stock Quantity *", min_value=1, value=25, step=1)
                with col_s2:
                    p_rating = st.number_input("Rating (1.0 to 5.0)", min_value=1.0, max_value=5.0, value=4.5, step=0.1)
                with col_s3:
                    p_rating_count = st.number_input("Rating Count", min_value=0, value=150, step=10)

                # Preset high-quality e-commerce images dropdown helper
                preset_images = {
                    "Custom URL": "",
                    "Smartphone / Mobile": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600&auto=format&fit=crop&q=80",
                    "Laptop / Computer": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&auto=format&fit=crop&q=80",
                    "Headphones / Audio": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&auto=format&fit=crop&q=80",
                    "Sneakers / Shoes": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&auto=format&fit=crop&q=80",
                    "Wrist Watch": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=600&auto=format&fit=crop&q=80",
                    "Appliance / Kitchen": "https://images.unsplash.com/photo-1584269600519-112d071b35e6?w=600&auto=format&fit=crop&q=80",
                    "Camera": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=600&auto=format&fit=crop&q=80",
                    "Backpack / Travel": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600&auto=format&fit=crop&q=80"
                }
                
                selected_preset = st.selectbox("Choose Sample Image or paste custom URL:", list(preset_images.keys()))
                
                if selected_preset != "Custom URL":
                    default_img = preset_images[selected_preset]
                else:
                    default_img = "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&auto=format&fit=crop&q=80"

                p_image = st.text_input("Product Image URL *", value=default_img)
                
                p_badge = st.selectbox(
                    "Promotional Badge",
                    ["Mubeen Assured", "Top Seller", "Deal of the Day", "Trending", "Hot Deal", "Best Value"]
                )

                p_desc = st.text_area("Product Description & Features *", value="Premium quality product with manufacturer warranty and durable build.", height=100)

                add_submit = st.form_submit_button("✨ Publish Product to Store", type="primary", use_container_width=True)

                if add_submit:
                    if not p_name or not p_cat or not p_brand or not p_image:
                        st.error("Please fill all mandatory fields (*)!")
                    elif p_price > p_mrp:
                        st.error("Selling Price cannot be higher than Maximum Retail Price (MRP)!")
                    else:
                        new_pid = db.add_product(
                            name=p_name,
                            category=p_cat,
                            brand=p_brand,
                            mrp=p_mrp,
                            price=p_price,
                            stock=p_stock,
                            rating=p_rating,
                            rating_count=p_rating_count,
                            image_url=p_image,
                            description=p_desc,
                            badge=p_badge
                        )
                        st.success(f"🎉 Product '{p_name}' successfully published! ID: {new_pid}")

        with form_c2:
            st.markdown("#### 👁️ Live Customer Preview")
            st.caption("This is how your product will look to customers on the homepage:")
            
            calc_discount = int(((p_mrp - p_price) / p_mrp) * 100) if p_mrp > p_price else 0
            
            st.markdown(f"""
                <div class="product-card" style="max-width: 320px; margin: 0 auto;">
                    <div>
                        <span class="product-badge">{p_badge}</span>
                        <div class="product-img-box">
                            <img src="{p_image}" alt="Preview" style="max-height: 190px;" onerror="this.src='https://via.placeholder.com/300?text=Product+Image'"/>
                        </div>
                        <div class="product-brand">{p_brand or 'BRAND'}</div>
                        <div class="product-title">{p_name or 'Sample Product Name'}</div>
                        <div style="margin: 8px 0;">
                            <span class="rating-badge">{p_rating:.1f} ★</span>
                            <span class="rating-count">({p_rating_count:,})</span>
                            <span class="assured-badge" style="float: right;">Assured <span>✓</span></span>
                        </div>
                        <div class="price-row">
                            <span class="current-price">₹{p_price:,.0f}</span>
                            <span class="mrp-price">₹{p_mrp:,.0f}</span>
                            <span class="discount-percentage">{calc_discount}% off</span>
                        </div>
                        <div class="free-delivery-tag">⚡ Free delivery</div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

    # 3. MANAGE INVENTORY
    elif admin_tab == "📋 Manage Inventory":
        st.markdown("### 📋 Manage Store Inventory & Catalog")
        
        all_prods = db.get_all_products(sort_by="Newest First")
        
        if not all_prods:
            st.warning("No products in the inventory.")
        else:
            # Table summary view
            df_prods = pd.DataFrame([{
                "ID": p["id"],
                "Name": p["name"],
                "Category": p["category"],
                "Brand": p["brand"],
                "Selling Price": f"₹{p['price']:,.0f}",
                "MRP": f"₹{p['mrp']:,.0f}",
                "Stock": p["stock"],
                "Rating": f"{p['rating']} ★",
                "Badge": p.get("badge", "-")
            } for p in all_prods])
            
            st.dataframe(df_prods, use_container_width=True)

            st.markdown("---")
            st.markdown("#### ✏️ Edit or Remove a Product")
            
            prod_names = {f"#{p['id']} - {p['name']} (Stock: {p['stock']})": p['id'] for p in all_prods}
            selected_item_str = st.selectbox("Select Product to Edit/Delete:", list(prod_names.keys()))
            selected_pid = prod_names[selected_item_str]
            curr_prod = db.get_product_by_id(selected_pid)

            if curr_prod:
                with st.form("edit_product_form"):
                    e_col1, e_col2 = st.columns(2)
                    with e_col1:
                        e_name = st.text_input("Product Name", value=curr_prod["name"])
                        e_cat = st.text_input("Category", value=curr_prod["category"])
                        e_brand = st.text_input("Brand", value=curr_prod["brand"])
                        e_badge = st.selectbox("Badge", ["Mubeen Assured", "Top Seller", "Deal of the Day", "Trending", "Hot Deal"], index=0)
                    with e_col2:
                        e_mrp = st.number_input("MRP (₹)", value=float(curr_prod["mrp"]))
                        e_price = st.number_input("Selling Price (₹)", value=float(curr_prod["price"]))
                        e_stock = st.number_input("Stock", value=int(curr_prod["stock"]))
                        e_rating = st.number_input("Rating", value=float(curr_prod["rating"]), min_value=1.0, max_value=5.0)

                    e_img = st.text_input("Image URL", value=curr_prod["image_url"])
                    e_desc = st.text_area("Description", value=curr_prod["description"])

                    btn_c1, btn_c2 = st.columns([1, 1])
                    with btn_c1:
                        update_sub = st.form_submit_button("💾 Save Changes", type="primary", use_container_width=True)
                    with btn_c2:
                        delete_sub = st.form_submit_button("🗑️ Delete Product", use_container_width=True)

                    if update_sub:
                        db.update_product(
                            product_id=selected_pid,
                            name=e_name,
                            category=e_cat,
                            brand=e_brand,
                            mrp=e_mrp,
                            price=e_price,
                            stock=e_stock,
                            rating=e_rating,
                            rating_count=curr_prod["rating_count"],
                            image_url=e_img,
                            description=e_desc,
                            badge=e_badge
                        )
                        st.success("✅ Product updated successfully!")
                        st.rerun()

                    if delete_sub:
                        db.delete_product(selected_pid)
                        st.success("🗑️ Product deleted successfully!")
                        st.rerun()

    # 4. CUSTOMER ORDERS (ADMIN)
    elif admin_tab == "🚚 Customer Orders":
        st.markdown("### 🚚 Incoming Customer Orders")
        orders = db.get_all_orders()

        if not orders:
            st.info("No orders received yet.")
        else:
            for ord_data in orders:
                status_class = f"status-{ord_data['status'].lower()}"
                
                with st.expander(f"📦 Order #{ord_data['order_id']} — ₹{ord_data['total_amount']:,.0f} | Status: {ord_data['status']}", expanded=False):
                    oc1, oc2 = st.columns([2, 1])
                    with oc1:
                        st.markdown(f"**Customer:** {ord_data['customer_name']} | **Phone:** {ord_data['customer_phone']}")
                        st.markdown(f"**Address:** {ord_data['delivery_address']}, {ord_data['city']} - {ord_data['pincode']}")
                        st.markdown(f"**Payment:** `{ord_data['payment_method']}` | **Date:** {ord_data['created_at']}")
                        
                        st.markdown("##### Purchased Items:")
                        for it in ord_data.get("items", []):
                            st.write(f"- {it['name']} (Qty: {it['quantity']}) — ₹{(it['price'] * it['quantity']):,.0f}")

                    with oc2:
                        st.markdown("##### Update Status:")
                        new_stat = st.selectbox(
                            "Order Status:",
                            ["Placed", "Packed", "Shipped", "Delivered", "Cancelled"],
                            index=["Placed", "Packed", "Shipped", "Delivered", "Cancelled"].index(ord_data["status"]) if ord_data["status"] in ["Placed", "Packed", "Shipped", "Delivered", "Cancelled"] else 0,
                            key=f"status_select_{ord_data['order_id']}"
                        )
                        if st.button("Update Status", key=f"btn_upd_{ord_data['order_id']}", use_container_width=True):
                            db.update_order_status(ord_data['order_id'], new_stat)
                            st.success(f"Status updated to '{new_stat}'!")
                            st.rerun()
