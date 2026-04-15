import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Data Transfer Dashboard", layout="wide")

st.title("📊 Project: Excel to Dashboard Transfer")
st.markdown("""
This professional dashboard automates the process of transferring data from **Excel files** to interactive **visualizations** using Streamlit and Plotly Express.
""")
st.divider()

try:
    
    df = pd.read_excel("data.xlsx")
    total_sales = df["ventes"].sum()
    avg_sales = df["ventes"].mean()
    product_count = len(df)

   
    c1, c2, c3 = st.columns(3)
    
    c1.metric("Total Revenue", f"{total_sales:,} DH")
    c2.metric("Average Sale Value", f"{int(avg_sales):,} DH")
    c3.metric("Total Products", product_count)

    st.divider()

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("📈 Sales by Product")
        
        fig_bar = px.bar(
            df, 
            x="produits", 
            y="ventes", 
            color="categorie", 
            title="Individual Product Revenue",
            labels={'produits': 'Product', 'ventes': 'Sales (DH)', 'categorie': 'Category'}
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    with col_right:
        st.subheader("📦 Stock Distribution")
       
        fig_pie = px.pie(
            df, 
            names="produits", 
            values="stock", 
            title="Current Inventory Levels",
            hole=0.4 
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    st.divider()
    col_a, col_b = st.columns([1, 2]) 
    
    with col_a:
        st.subheader("Category Performance")
        st.write("This section analyzes the total sales volume across different product categories.")
    
        df_cat = df.groupby("categorie")["ventes"].sum().reset_index()
        
        df_display = df_cat.rename(columns={"categorie": "Category", "ventes": "Total Sales (DH)"})
        st.dataframe(df_display, hide_index=True, use_container_width=True)

    with col_b:
        
        fig_cat = px.bar(
            df_cat, 
            x="categorie", 
            y="ventes", 
            color="categorie", 
            text_auto='.2s', 
            title="Revenue Distribution by Category"
        )
        fig_cat.update_layout(xaxis_title="Product Category", yaxis_title="Sales (DH)")
        st.plotly_chart(fig_cat, use_container_width=True)

    
    st.divider()
    with st.expander("👁️ View Raw Data (Source: Excel)"):
        st.dataframe(df, use_container_width=True)

except Exception as e:
    
    st.error("🚨 Error: Data loading failed.")
    st.warning(f"Technical details: {e}")
    st.info("Ensure 'data.xlsx' is in the same directory and contains columns: 'produits', 'ventes', 'stock', and 'categorie'.")


st.caption("Dashboard built with Python, Pandas, and Streamlit.")