
import streamlit as st


def show_complaint_form():

    st.markdown("""
    <style>
    textarea {
        color: #1f2937 !important;
        background-color: white !important;
    }

    [data-testid="stWidgetLabel"] p {
        color: #183b2b !important;
        font-weight: 600 !important;
    }

    div.stButton > button {
        width: 100%;
        min-height: 50px;
        background-color: #16834a;
        color: white;
        font-size: 18px;
        font-weight: 700;
        border-radius: 12px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.title("Submit a Complaint")

    st.write("Report a cleanliness issue in your area.")

    st.subheader("Location Details")

    city = st.selectbox("Select City", ["Karachi"])

    zone = st.selectbox(
        "Select Zone",
        ["Select Zone", "Malir", "Korangi", "Orangi"]
    )

    st.subheader("Upload a Photo")

    image = st.file_uploader(
        "Upload a picture of the dirty area",
        type=["jpg", "jpeg", "png"]
    )

    if image:
        st.image(image, caption="Complaint Photo", use_container_width=True)

    st.subheader("Describe the Problem")

    description = st.text_area(
        "Write details about the issue",
        placeholder="Describe the cleanliness problem...",
        height=130
    )

    if st.button("Submit Complaint", use_container_width=True):

        if zone == "Select Zone":
            st.error("Please select your zone.")

        elif image is None:
            st.error("Please upload a photo.")

        elif not description.strip():
            st.error("Please describe the problem.")

        else:
            if "complaints" not in st.session_state:
                st.session_state.complaints = []

            complaint_number = len(st.session_state.complaints) + 1
            complaint_id = f"SAF-{complaint_number:04d}"

            complaint = {
                "id": complaint_id,
                "city": city,
                "zone": zone,
                "description": description,
                "status": "Pending"
            }

            st.session_state.complaints.append(complaint)

            st.success("Complaint submitted successfully!")

            st.subheader("Your Complaint Details")
            st.write(f"**Complaint ID:** {complaint_id}")
            st.write(f"**City:** {city}")
            st.write(f"**Zone:** {zone}")
            st.write("**Status:** Pending")

            st.info(
                "Please save your Complaint ID to track your report."
            )
