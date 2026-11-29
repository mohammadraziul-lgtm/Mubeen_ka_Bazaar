# Glassmorphism Theme Styles for "Mubeen ka Bazaar"

CUSTOM_CSS = """
<style>
/* Import Modern Google Fonts: Plus Jakarta Sans / Outfit / Inter */
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Outfit:wght@400;600;700;800;900&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
}

/* Dynamic Aurora Mesh Gradient Background for Glassmorphism */
.stApp {
    background: 
        radial-gradient(circle at 10% 15%, rgba(40, 116, 240, 0.35) 0%, transparent 40%),
        radial-gradient(circle at 90% 10%, rgba(255, 159, 0, 0.22) 0%, transparent 40%),
        radial-gradient(circle at 50% 50%, rgba(99, 102, 241, 0.18) 0%, transparent 50%),
        radial-gradient(circle at 80% 85%, rgba(14, 165, 233, 0.25) 0%, transparent 45%),
        radial-gradient(circle at 15% 90%, rgba(236, 72, 153, 0.15) 0%, transparent 40%),
        linear-gradient(145deg, #070c18 0%, #0c162d 50%, #091024 100%) !important;
    background-attachment: fixed !important;
    color: #f1f5f9 !important;
}

/* Glassmorphic Sidebar */
[data-testid="stSidebar"] {
    background: rgba(12, 22, 45, 0.65) !important;
    backdrop-filter: blur(28px) saturate(200%) !important;
    -webkit-backdrop-filter: blur(28px) saturate(200%) !important;
    border-right: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 10px 0 35px rgba(0, 0, 0, 0.5) !important;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

/* Floating Glassmorphism Header */
.flipkart-header {
    background: rgba(20, 42, 95, 0.45) !important;
    backdrop-filter: blur(25px) saturate(200%) !important;
    -webkit-backdrop-filter: blur(25px) saturate(200%) !important;
    border: 1px solid rgba(255, 255, 255, 0.18) !important;
    border-radius: 18px !important;
    padding: 16px 28px !important;
    margin-bottom: 24px !important;
    box-shadow: 0 12px 36px 0 rgba(0, 0, 0, 0.35), inset 0 1px 1px 0 rgba(255, 255, 255, 0.3) !important;
    display: flex;
    align-items: center;
    justify-content: space-between;
    color: white;
}

.brand-title {
    font-family: 'Outfit', sans-serif !important;
    font-size: 28px;
    font-weight: 900;
    font-style: italic;
    background: linear-gradient(90deg, #ffffff 0%, #70aaff 60%, #ffe500 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin: 0;
    line-height: 1.1;
    letter-spacing: -0.5px;
    text-shadow: 0 0 25px rgba(40, 116, 240, 0.6);
}

.brand-subtitle {
    font-size: 11px;
    color: #cbd5e1;
    font-style: italic;
    font-weight: 600;
    letter-spacing: 0.5px;
    display: flex;
    align-items: center;
    gap: 4px;
    margin-top: 3px;
}

.brand-plus-badge {
    background: linear-gradient(135deg, #ffe500 0%, #ff9f00 100%);
    color: #0b1329 !important;
    font-size: 10px;
    font-weight: 900;
    padding: 2px 8px;
    border-radius: 6px;
    margin-left: 4px;
    font-style: normal;
    box-shadow: 0 0 12px rgba(255, 229, 0, 0.5);
}

/* Glassmorphic Top Offers Banner */
.fk-banner {
    background: linear-gradient(135deg, rgba(40, 116, 240, 0.28) 0%, rgba(99, 102, 241, 0.2) 50%, rgba(15, 23, 42, 0.4) 100%) !important;
    backdrop-filter: blur(20px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
    border: 1px solid rgba(255, 255, 255, 0.16) !important;
    border-radius: 20px !important;
    padding: 24px 32px !important;
    color: white;
    margin-bottom: 26px !important;
    box-shadow: 0 16px 40px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.25) !important;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.fk-banner h2 {
    color: #ffffff !important;
    font-family: 'Outfit', sans-serif !important;
    font-size: 28px;
    font-weight: 800;
    margin: 0 0 6px 0;
    text-shadow: 0 2px 10px rgba(0, 0, 0, 0.3);
}

.fk-banner p {
    color: #cbd5e1;
    font-size: 14px;
    margin: 0;
}

.banner-tag {
    background: linear-gradient(90deg, #ffe500, #ff9f00);
    color: #0c162d;
    font-weight: 900;
    font-size: 11px;
    padding: 4px 12px;
    border-radius: 30px;
    display: inline-block;
    margin-bottom: 8px;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    box-shadow: 0 0 15px rgba(255, 229, 0, 0.4);
}

/* Glassmorphism Product Card */
.product-card {
    background: rgba(255, 255, 255, 0.05) !important;
    backdrop-filter: blur(18px) saturate(190%) !important;
    -webkit-backdrop-filter: blur(18px) saturate(190%) !important;
    border-radius: 18px !important;
    padding: 16px !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    box-shadow: 0 8px 30px 0 rgba(0, 0, 0, 0.35), inset 0 1px 0 0 rgba(255, 255, 255, 0.18) !important;
    transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: relative;
    overflow: hidden;
}

.product-card:hover {
    background: rgba(255, 255, 255, 0.09) !important;
    box-shadow: 0 16px 45px 0 rgba(40, 116, 240, 0.35), inset 0 1px 2px 0 rgba(255, 255, 255, 0.3) !important;
    transform: translateY(-6px) scale(1.015);
    border-color: rgba(96, 165, 250, 0.6) !important;
}

.product-badge {
    position: absolute;
    top: 12px;
    left: 12px;
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.85) 0%, rgba(220, 38, 38, 0.95) 100%);
    backdrop-filter: blur(8px);
    color: white;
    font-size: 10px;
    font-weight: 800;
    padding: 3px 10px;
    border-radius: 6px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    z-index: 2;
    border: 1px solid rgba(255, 255, 255, 0.2);
    box-shadow: 0 4px 12px rgba(220, 38, 38, 0.4);
}

.assured-badge {
    background: rgba(40, 116, 240, 0.3);
    backdrop-filter: blur(6px);
    color: #93c5fd;
    font-size: 10px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 6px;
    display: inline-flex;
    align-items: center;
    gap: 3px;
    border: 1px solid rgba(147, 197, 253, 0.3);
}

.assured-badge span {
    color: #ffe500;
    font-weight: 900;
}

.product-img-box {
    width: 100%;
    height: 190px;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    margin-bottom: 14px;
    background: rgba(255, 255, 255, 0.03);
    backdrop-filter: blur(8px);
    border-radius: 12px;
    border: 1px solid rgba(255, 255, 255, 0.08);
}

.product-img-box img {
    max-width: 100%;
    max-height: 100%;
    object-fit: cover;
    transition: transform 0.4s cubic-bezier(0.4, 0, 0.2, 1);
    border-radius: 8px;
}

.product-card:hover .product-img-box img {
    transform: scale(1.08);
}

.product-brand {
    font-size: 11px;
    color: #94a3b8;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.8px;
    margin-bottom: 3px;
}

.product-title {
    font-size: 15px;
    font-weight: 600;
    color: #f8fafc;
    line-height: 1.4;
    margin-bottom: 8px;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
    height: 42px;
}

.rating-badge {
    background: rgba(34, 197, 94, 0.2);
    backdrop-filter: blur(6px);
    border: 1px solid rgba(74, 222, 128, 0.4);
    color: #4ade80;
    font-size: 11px;
    font-weight: 800;
    padding: 2px 8px;
    border-radius: 6px;
    display: inline-flex;
    align-items: center;
    gap: 3px;
    box-shadow: 0 0 10px rgba(34, 197, 94, 0.15);
}

.rating-count {
    font-size: 12px;
    color: #94a3b8;
    margin-left: 6px;
}

.price-row {
    display: flex;
    align-items: baseline;
    gap: 8px;
    margin: 12px 0 6px 0;
}

.current-price {
    font-size: 21px;
    font-weight: 900;
    color: #38bdf8;
    text-shadow: 0 0 15px rgba(56, 189, 248, 0.35);
}

.mrp-price {
    font-size: 13px;
    color: #64748b;
    text-decoration: line-through;
}

.discount-percentage {
    font-size: 13px;
    color: #4ade80;
    font-weight: 800;
    text-shadow: 0 0 8px rgba(74, 222, 128, 0.3);
}

.free-delivery-tag {
    font-size: 11px;
    color: #34d399;
    font-weight: 700;
    margin-bottom: 10px;
    letter-spacing: 0.3px;
}

/* Glass Details Card */
.glass-container {
    background: rgba(255, 255, 255, 0.06) !important;
    backdrop-filter: blur(20px) saturate(190%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(190%) !important;
    border-radius: 18px !important;
    padding: 22px !important;
    border: 1px solid rgba(255, 255, 255, 0.15) !important;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.2) !important;
}

/* Price Details Glass Card */
.price-details-card {
    background: rgba(255, 255, 255, 0.05) !important;
    backdrop-filter: blur(20px) saturate(190%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(190%) !important;
    border-radius: 18px !important;
    padding: 22px 26px !important;
    border: 1px solid rgba(255, 255, 255, 0.15) !important;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.2) !important;
}

.price-details-title {
    font-size: 15px;
    font-weight: 800;
    color: #94a3b8;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    padding-bottom: 12px;
    margin-bottom: 16px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.price-breakdown-row {
    display: flex;
    justify-content: space-between;
    margin-bottom: 14px;
    font-size: 15px;
    color: #e2e8f0;
}

.price-breakdown-total {
    display: flex;
    justify-content: space-between;
    margin-top: 16px;
    padding-top: 16px;
    border-top: 1px dashed rgba(255, 255, 255, 0.18);
    font-size: 20px;
    font-weight: 900;
    color: #38bdf8;
    text-shadow: 0 0 15px rgba(56, 189, 248, 0.3);
}

.savings-banner {
    background: rgba(34, 197, 94, 0.15) !important;
    backdrop-filter: blur(10px) !important;
    color: #4ade80 !important;
    padding: 12px 16px !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    font-size: 14px !important;
    margin-top: 18px !important;
    border: 1px solid rgba(74, 222, 128, 0.35) !important;
    box-shadow: 0 0 20px rgba(34, 197, 94, 0.15) !important;
}

/* Glassmorphism Admin Metric Card */
.admin-card {
    background: rgba(255, 255, 255, 0.05) !important;
    backdrop-filter: blur(20px) saturate(190%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(190%) !important;
    border-radius: 18px !important;
    padding: 22px !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    box-shadow: 0 10px 30px rgba(0, 0, 0, 0.35), inset 0 1px 1px rgba(255, 255, 255, 0.18) !important;
    text-align: center;
    transition: all 0.25s ease;
}

.admin-card:hover {
    transform: translateY(-4px);
    border-color: rgba(96, 165, 250, 0.5);
    box-shadow: 0 16px 40px rgba(40, 116, 240, 0.25);
}

.admin-card-val {
    font-family: 'Outfit', sans-serif !important;
    font-size: 32px;
    font-weight: 900;
    color: #38bdf8;
    margin-top: 6px;
    text-shadow: 0 0 20px rgba(56, 189, 248, 0.35);
}

.admin-card-label {
    font-size: 12px;
    color: #94a3b8;
    text-transform: uppercase;
    font-weight: 700;
    letter-spacing: 0.8px;
}

/* Status Badges */
.status-badge {
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 800;
    display: inline-block;
    backdrop-filter: blur(6px);
}
.status-placed { background: rgba(56, 189, 248, 0.2); color: #38bdf8; border: 1px solid rgba(56, 189, 248, 0.4); }
.status-packed { background: rgba(251, 191, 36, 0.2); color: #fbbf24; border: 1px solid rgba(251, 191, 36, 0.4); }
.status-shipped { background: rgba(129, 140, 248, 0.2); color: #818cf8; border: 1px solid rgba(129, 140, 248, 0.4); }
.status-delivered { background: rgba(74, 222, 128, 0.2); color: #4ade80; border: 1px solid rgba(74, 222, 128, 0.4); }
.status-cancelled { background: rgba(248, 113, 113, 0.2); color: #f87171; border: 1px solid rgba(248, 113, 113, 0.4); }

/* Glass Button Styles */
div.stButton > button {
    background: rgba(255, 255, 255, 0.08) !important;
    backdrop-filter: blur(14px) !important;
    -webkit-backdrop-filter: blur(14px) !important;
    border: 1px solid rgba(255, 255, 255, 0.2) !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    color: #f8fafc !important;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2), inset 0 1px 0 rgba(255, 255, 255, 0.15) !important;
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1) !important;
}

div.stButton > button:hover {
    background: rgba(40, 116, 240, 0.35) !important;
    border-color: rgba(96, 165, 250, 0.6) !important;
    box-shadow: 0 8px 25px rgba(40, 116, 240, 0.4), inset 0 1px 1px rgba(255, 255, 255, 0.3) !important;
    transform: translateY(-2px) !important;
    color: #ffffff !important;
}

div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, rgba(255, 159, 0, 0.85) 0%, rgba(251, 100, 27, 0.95) 100%) !important;
    border: 1px solid rgba(255, 255, 255, 0.35) !important;
    box-shadow: 0 6px 20px rgba(251, 100, 27, 0.45), inset 0 1px 2px rgba(255, 255, 255, 0.4) !important;
    color: #ffffff !important;
}

div.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, rgba(255, 159, 0, 1) 0%, rgba(251, 100, 27, 1) 100%) !important;
    box-shadow: 0 10px 30px rgba(251, 100, 27, 0.65), inset 0 1px 2px rgba(255, 255, 255, 0.5) !important;
    transform: translateY(-2px) !important;
}

/* Glassmorphism Inputs, Selectboxes, Sliders, Expanders */
div[data-baseweb="input"], div[data-baseweb="select"] > div, div[data-baseweb="textarea"] {
    background: rgba(255, 255, 255, 0.05) !important;
    backdrop-filter: blur(12px) !important;
    -webkit-backdrop-filter: blur(12px) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-radius: 12px !important;
    color: #f8fafc !important;
    box-shadow: inset 0 1px 2px rgba(0, 0, 0, 0.25) !important;
}

input, select, textarea {
    color: #f8fafc !important;
}

div[data-testid="stExpander"] {
    background: rgba(255, 255, 255, 0.04) !important;
    backdrop-filter: blur(16px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(16px) saturate(180%) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 16px !important;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3) !important;
    margin-bottom: 14px !important;
}

div[data-testid="stExpander"]:hover {
    border-color: rgba(255, 255, 255, 0.22) !important;
}

/* Streamlit Forms & Radio items */
div[data-testid="stForm"] {
    background: rgba(255, 255, 255, 0.04) !important;
    backdrop-filter: blur(20px) !important;
    -webkit-backdrop-filter: blur(20px) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-radius: 18px !important;
    padding: 24px !important;
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.35) !important;
}

/* Streamlit Dataframe skinning */
div[data-testid="stDataFrame"] {
    background: rgba(255, 255, 255, 0.04) !important;
    backdrop-filter: blur(16px) !important;
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 14px !important;
    overflow: hidden !important;
}

/* Text glow headers */
h1, h2, h3, h4, h5, h6 {
    color: #f8fafc !important;
}

/* Radio button text */
div[role="radiogroup"] label {
    color: #e2e8f0 !important;
}

</style>
"""

def get_fk_header_html(cart_item_count=0):
    return f"""
    <div class="flipkart-header">
        <div style="display: flex; align-items: center; gap: 20px;">
            <div>
                <h1 class="brand-title">Mubeen ka Bazaar</h1>
                <div class="brand-subtitle">
                    Explore <span>Plus</span>
                    <span class="brand-plus-badge">✦ PLUS</span>
                </div>
            </div>
        </div>
        <div style="display: flex; align-items: center; gap: 15px;">
            <div style="background: rgba(255, 255, 255, 0.08); backdrop-filter: blur(12px); border: 1px solid rgba(255, 255, 255, 0.2); padding: 8px 18px; border-radius: 30px; font-size: 13px; font-weight: 700; color: #f8fafc; box-shadow: 0 4px 15px rgba(0,0,0,0.2);">
                🛒 Cart: <span style="background: linear-gradient(135deg, #ffe500, #ff9f00); color: #0b1329; padding: 2px 9px; border-radius: 12px; font-weight: 900; margin-left: 4px;">{cart_item_count}</span>
            </div>
            <div style="background: linear-gradient(135deg, rgba(40, 116, 240, 0.4), rgba(99, 102, 241, 0.4)); backdrop-filter: blur(12px); border: 1px solid rgba(255, 255, 255, 0.25); color: #ffffff; font-weight: 800; font-size: 13px; padding: 8px 20px; border-radius: 10px; box-shadow: 0 4px 16px rgba(40, 116, 240, 0.3);">
                ⚡ India's Mega Store
            </div>
        </div>
    </div>
    """

def get_banner_html():
    return """
    <div class="fk-banner">
        <div>
            <span class="banner-tag">BIGGEST DEALS LIVE NOW</span>
            <h2>Big Billion Bazaar Sale!</h2>
            <p>Up to 70% Off on Top Brands • Free Delivery on all Orders • Mubeen Assured Quality Guarantee</p>
        </div>
        <div style="font-size: 55px; opacity: 0.95; filter: drop-shadow(0 4px 15px rgba(0,0,0,0.4));">
            🛍️✨
        </div>
    </div>
    """
