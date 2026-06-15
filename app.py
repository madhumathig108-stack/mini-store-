import streamlit as st

st.set_page_config(
    page_title="MiniStore",
    page_icon="🛍️",
    layout="wide"
)

# ---------------------------
# Product Database
# ---------------------------
products = [
    {
        "name": "Wireless Bluetooth Headphones",
        "price": 79.99,
        "description": "Premium over-ear headphones with noise cancellation and 30-hour battery life.",
        "category": "Electronics"
    },
    {
        "name": "Smart Fitness Watch",
        "price": 129.99,
        "description": "Track your health, workouts, sleep, and notifications in real-time.",
        "category": "Wearables"
    },
    {
        "name": "Mechanical Keyboard",
        "price": 89.99,
        "description": "RGB backlit keyboard with tactile switches.",
        "category": "Electronics"
    },
    {
        "name": "Minimalist Backpack",
        "price": 54.99,
        "description": "Stylish and durable backpack.",
        "category": "Fashion"
    },
    {
        "name": "Portable Coffee Maker",
        "price": 39.99,
        "description": "Brew fresh coffee anywhere.",
        "category": "Home & Kitchen"
    },
    {
        "name": "LED Desk Lamp",
        "price": 29.99,
        "description": "Adjustable brightness desk lamp.",
        "category": "Home & Kitchen"
    }
]

# Save products so chatbot can access them
st.session_state["products"] = products

# ---------------------------
# CSS
# ---------------------------
st.markdown("""
<style>

.hero{
    background:linear-gradient(135deg,#4f46e5,#7c3aed);
    color:white;
    padding:40px;
    border-radius:15px;
    text-align:center;
}

.card{
    background:white;
    padding:20px;
    border-radius:12px;
    box-shadow:0px 2px 10px rgba(0,0,0,0.1);
    margin-bottom:20px;
}

.support-btn{
    position:fixed;
    bottom:20px;
    right:20px;
    background:#4f46e5;
    color:white;
    padding:15px 20px;
    border-radius:50px;
    text-decoration:none;
    font-weight:bold;
    z-index:999;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# Sidebar
# ---------------------------
st.sidebar.title("🛍️ MiniStore")

categories = ["All"] + sorted(
    list(set([p["category"] for p in products]))
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

st.sidebar.markdown("---")

st.sidebar.subheader("🛒 Shopping Cart")
st.sidebar.write("Items: 3")
st.sidebar.write("Total: $249.97")

# ---------------------------
# Hero Section
# ---------------------------
st.markdown("""
<div class='hero'>
<h1>🛍️ MiniStore</h1>
<p>Your One-Stop Online Shopping Destination</p>
</div>
""", unsafe_allow_html=True)

st.write("Browse our featured collection below.")

# ---------------------------
# Filter Products
# ---------------------------
if selected_category == "All":
    filtered_products = products
else:
    filtered_products = [
        p for p in products
        if p["category"] == selected_category
    ]

# ---------------------------
# Product Cards
# ---------------------------
cols = st.columns(3)

for i, product in enumerate(filtered_products):
    with cols[i % 3]:
        st.markdown(f"""
        <div class="card">
        <h3>{product['name']}</h3>
        <p><b>Category:</b> {product['category']}</p>
        <p>{product['description']}</p>
        <h4>${product['price']}</h4>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Add to Cart",
            key=f"product_{i}"
        )

# ---------------------------
# Floating Support Button
# ---------------------------
st.markdown("""
<a class="support-btn"
href="/Support_Chatbot"
target="_self">
💬 Support
</a>
""", unsafe_allow_html=True)
