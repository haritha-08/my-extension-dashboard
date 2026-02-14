import streamlit as st
import json
import datetime

st.set_page_config(page_title="Extension Dashboard", layout="wide")

st.title("🚀 Chrome Extension Dashboard")

# Fake example storage (replace with DB later)
if "data" not in st.session_state:
    st.session_state.data = []

st.subheader("Submit New Data")

with st.form("data_form"):
    name = st.text_input("Enter Name")
    message = st.text_area("Enter Message")
    submit = st.form_submit_button("Submit")

    if submit:
        new_entry = {
            "name": name,
            "message": message,
            "time": str(datetime.datetime.now())
        }
        st.session_state.data.append(new_entry)
        st.success("Data Added Successfully!")

st.subheader("📊 Submitted Data")

for item in st.session_state.data:
    st.write(f"👤 {item['name']}")
    st.write(f"💬 {item['message']}")
    st.write(f"⏰ {item['time']}")
    st.markdown("---")
