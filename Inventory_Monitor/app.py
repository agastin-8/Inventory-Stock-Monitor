
import streamlit as st
import pandas as pd
from utils.ai_agent import generate_reorder_draft

# Page configuration
st.set_page_config(
    page_title="Inventory Stock Monitor",
    page_icon="📦",
    layout="wide"
)

# Dashboard title
st.title("📦 Inventory Stock Monitor")
st.write("Monitor your inventory and identify low-stock products.")

# Sidebar settings
st.sidebar.header("Stock Settings")

threshold = st.sidebar.number_input(
    "Minimum Stock Threshold",
    min_value=0,
    value=10,
    step=1
)

# CSV Upload
st.sidebar.subheader("Upload Inventory")

uploaded_file = st.sidebar.file_uploader(
    "Choose CSV File",
    type=["csv"]
)

# Load inventory
try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_csv("inventory.csv")

except FileNotFoundError:
    st.error("Inventory CSV file not found!")
    st.stop()

except Exception as e:
    st.error(f"CSV loading error: {e}")
    st.stop()

# Validate columns
required_columns = ["Product", "Quantity", "Price"]

if not all(col in df.columns for col in required_columns):
    st.error("CSV must contain Product, Quantity and Price columns.")
    st.stop()

# Validate numeric values
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Price"] = pd.to_numeric(df["Price"], errors="coerce")

if df[["Quantity", "Price"]].isnull().any().any():
    st.error("Quantity and Price must contain valid numbers.")
    st.stop()

if (df["Quantity"] < 0).any() or (df["Price"] < 0).any():
    st.error("Quantity and Price cannot be negative.")
    st.stop()

# Low stock detection
low_stock = df[df["Quantity"] < threshold]

# Inventory Analytics
st.divider()
st.subheader("📊 Inventory Analytics")

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.write("**Product-wise Stock Quantity**")
    stock_chart = df.set_index("Product")[["Quantity"]]
    st.bar_chart(stock_chart)

with chart_col2:
    st.write("**Product-wise Stock Value**")
    value_df = df.copy()
    value_df["Stock Value"] = (
        value_df["Quantity"] * value_df["Price"]
    )
    value_chart = value_df.set_index("Product")[["Stock Value"]]
    st.bar_chart(value_chart)

st.metric(
    "Total Inventory Value",
    f"₹{(df['Quantity'] * df['Price']).sum():,.2f}"
)

# Use updated inventory if available
if "updated_inventory" in st.session_state:
    df = st.session_state["updated_inventory"].copy()

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Products", len(df))
col2.metric("Low Stock Items", len(low_stock))
col3.metric("Total Stock Units", int(df["Quantity"].sum()))

 


# Complete Inventory with Search and Category Filter
st.subheader("📋 Complete Inventory")

search = st.text_input(
    "🔍 Search Product",
    placeholder="Enter product name..."
)

# Clean CSV column names
df.columns = df.columns.str.strip()

if "Category" in df.columns:
    categories = ["All"] + sorted(
        df["Category"].dropna().astype(str).unique().tolist()
    )

    selected_category = st.selectbox(
        "Filter by Category",
        categories
    )

    filtered_df = df.copy()

    if selected_category != "All":
        filtered_df = filtered_df[
            filtered_df["Category"].astype(str) == selected_category
        ]
else:
    filtered_df = df.copy()
    st.info("Add a Category column to your CSV to use category filtering.")

if search:
    filtered_df = filtered_df[
        filtered_df["Product"].astype(str).str.contains(
            search,
            case=False,
            na=False
        )
    ]

st.dataframe(filtered_df, use_container_width=True)




# Update Product Stock
st.divider()
st.subheader("✏️ Update Stock Quantity")

if not df.empty:
    selected_product = st.selectbox(
        "Select Product",
        df["Product"].astype(str).tolist(),
        key="update_product"
    )

    current_quantity = int(
        df.loc[
            df["Product"].astype(str) == selected_product,
            "Quantity"
        ].iloc[0]
    )

    new_quantity = st.number_input(
        "New Stock Quantity",
        min_value=0,
        value=current_quantity,
        step=1,
        key="new_quantity"
    )

    if st.button("Update Stock"):
        df.loc[
            df["Product"].astype(str) == selected_product,
            "Quantity"
        ] = new_quantity

        st.session_state["updated_inventory"] = df.copy()

        st.success("Stock quantity updated successfully!")
        st.rerun()



# Download updated inventory
if "updated_inventory" in st.session_state:
    st.download_button(
        label="Download Updated Inventory CSV",
        data=st.session_state["updated_inventory"].to_csv(index=False),
        file_name="updated_inventory.csv",
        mime="text/csv"
    )
    # Delete Product
st.divider()
st.subheader("🗑️ Delete Product")

if not df.empty:
    delete_product = st.selectbox(
        "Select Product to Delete",
        df["Product"].astype(str).tolist(),
        key="delete_product"
    )

    if st.button("Delete Product"):
        updated_df = df[
            df["Product"].astype(str) != delete_product
        ].copy()

        st.session_state["updated_inventory"] = updated_df

        st.success(f"{delete_product} deleted successfully!")
        st.rerun()
else:
    st.info("No products available to delete.")





# Low stock alerts
st.subheader("⚠️ Low Stock Alerts")

if not low_stock.empty:
    st.dataframe(
        low_stock.style.map(
            lambda x: "background-color: #ffcccc; color: #990000",
            subset=["Quantity"]
        ),
        use_container_width=True
    )
else:
    st.success("All products have sufficient stock!")

# AI Reorder Drafter
st.divider()
st.subheader("🤖 AI Reorder Drafter")

st.write("Generate reorder messages for low-stock products.")

reorder_prompt = st.text_area(
    "Additional Instructions",
    placeholder="Example: Request urgent delivery within 2 days.",
    key="reorder_prompt"
)

if st.button("Generate Reorder Draft"):

    draft = generate_reorder_draft(
        low_stock,
        reorder_prompt
    )

    st.subheader("Generated Reorder Message")

    edited_draft = st.text_area(
        "Edit your draft",
        value=draft,
        height=250,
        key="generated_draft"
    )

    st.code(edited_draft, language=None)

    st.download_button(
        label="Download Reorder Draft",
        data=edited_draft,
        file_name="reorder_draft.txt",
        mime="text/plain"
    )
