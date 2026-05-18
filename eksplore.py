import streamlit as st

st.title("Hello GeeksForGeeks !!!")

#pembuatan header
st.header("This is a header") 
st.subheader("This is a subheader")

#membuat teks
st.text("Hello GeeksForGeeks!!!")

#membuat markdown
st.markdown("### This is a markdown")

#tampilan Success, Info, Warning, Error and Exception
st.success("Success")

st.info("Information")

st.warning("Warning")

st.error("Error")

exp = ZeroDivisionError("Trying to divide by Zero")
st.exception(exp)