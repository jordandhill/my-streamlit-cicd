import streamlit as st

st.title("About")
st.write("This is a multi-page Streamlit app deployed to Snowflake via GitHub Actions CI/CD.")

st.subheader("How It Works")
st.markdown("""
1. Push code changes to the GitHub repository
2. GitHub Actions workflow triggers automatically
3. Snowflake CLI deploys the updated app to Snowflake
4. App is immediately available in Snowsight
""")
