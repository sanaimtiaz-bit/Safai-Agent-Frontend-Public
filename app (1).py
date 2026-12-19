
import streamlit as st
from citizen import show_complaint_form

st.set_page_config(
    page_title="Safai Agent",
    page_icon="🧹",
    layout="wide"
)

if "page" not in st.session_state:
    st.session_state.page = "home"

st.title("🧹 Safai Agent")
st.subheader("AI-Powered Cleanliness Management System")

if st.session_state.page == "home":

    st.write("Help make your community cleaner!")

    if st.button("Submit a Complaint"):
        st.session_state.page = "complaint"
        st.rerun()

    if st.button("Track My Complaint"):
        st.info("Complaint tracking will be added soon.")

    if st.button("Admin Dashboard"):
        st.info("Admin dashboard will be added soon.")

elif st.session_state.page == "complaint":

    show_complaint_form()

    if st.button("⬅ Back to Home"):
        st.session_state.page = "home"
        st.rerun()
