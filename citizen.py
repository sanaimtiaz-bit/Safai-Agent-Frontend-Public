
import streamlit as st

def show_complaint_form():

    st.title("📝 Submit a Complaint")

    st.write("Report a cleanliness issue in your area.")

    st.subheader("Upload a Photo")

    image = st.file_uploader(
        "Choose a garbage or dirty area photo",
        type=["jpg", "jpeg", "png"]
    )

    st.subheader("Describe the Problem")

    description = st.text_area(
        "Write details about the cleanliness issue"
    )

    if st.button("Submit Complaint"):

        if image is None:
            st.error("Please upload a photo first.")

        else:
            st.success("Complaint details received!")
