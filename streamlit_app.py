import streamlit as st
from snowflake.snowpark.context import get_active_session

st.set_page_config(page_title="My App", page_icon=":snowflake:", layout="wide")

st.title("My Streamlit App")
st.write("This app was deployed automatically via CI/CD!")

session = get_active_session()

st.subheader("Current User Info")
result = session.sql("SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE()").collect()
if result:
    col1, col2, col3 = st.columns(3)
    col1.metric("User", result[0][0])
    col2.metric("Role", result[0][1])
    col3.metric("Warehouse", result[0][2])

st.subheader("Sample Query")
query = st.text_area("Enter a SQL query:", "SELECT 1 AS value")
if st.button("Run Query"):
    try:
        df = session.sql(query).to_pandas()
        st.dataframe(df)
    except Exception as e:
        st.error(f"Error: {e}")
