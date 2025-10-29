import streamlit as st
import pandas as pd
from datetime import datetime

# Set page configuration
st.set_page_config(
    page_title="Databricks Streamlit App",
    page_icon="🚀",
    layout="wide"
)

# Title and description
st.title("🚀 Simple Databricks Streamlit App")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("About")
    st.info("This is a simple Streamlit app deployed on Databricks.")
    st.markdown(f"**Current Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

# Main content
col1, col2 = st.columns(2)

with col1:
    st.header("📊 Sample Data")
    # Create sample data
    data = pd.DataFrame({
        'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
        'Age': [25, 30, 35, 28, 32],
        'City': ['New York', 'San Francisco', 'Boston', 'Seattle', 'Austin'],
        'Score': [85, 92, 78, 88, 95]
    })
    st.dataframe(data, use_container_width=True)

with col2:
    st.header("📈 Visualization")
    st.bar_chart(data.set_index('Name')['Score'])

# Interactive section
st.markdown("---")
st.header("🎮 Interactive Section")

col3, col4 = st.columns(2)

with col3:
    name = st.text_input("Enter your name:", placeholder="John Doe")
    age = st.slider("Select your age:", 18, 100, 25)
    
with col4:
    city = st.selectbox("Select your city:", 
                        ['New York', 'San Francisco', 'Boston', 'Seattle', 'Austin', 'Other'])
    score = st.number_input("Enter your score:", min_value=0, max_value=100, value=85)

if st.button("Add to Data", type="primary"):
    if name:
        new_row = pd.DataFrame({
            'Name': [name],
            'Age': [age],
            'City': [city],
            'Score': [score]
        })
        st.success(f"✅ Added {name} to the dataset!")
        st.dataframe(new_row, use_container_width=True)
    else:
        st.warning("⚠️ Please enter a name first!")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center'>
        <p>Built with ❤️ using Streamlit on Databricks</p>
    </div>
    """,
    unsafe_allow_html=True
)

