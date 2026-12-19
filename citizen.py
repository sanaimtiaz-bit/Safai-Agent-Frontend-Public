
import streamlit as st


def show_complaint_form():

    # Custom CSS Styling
    st.markdown("""
    <style>

    /* Description Text */
    textarea {
        color: #1f2937 !important;
        background-color: #ffffff !important;
        caret-color: #1f2937 !important;
    }

    textarea::placeholder {
        color: #6b7280 !important;
        opacity: 1 !important;
    }

    /* Photo Upload Area */
    [data-testid="stFileUploaderDropzone"] {
        background-color: #ffffff !important;
        border: 2px dashed #16834a !important;
    }

    [data-testid="stFileUploaderDropzone"] button {
        background-color: #16834a !important;
        color: #ffffff !important;
        border: none !important;
        font-size: 16px !important;
        font-weight: bold !important;
    }

    [data-testid="stFileUploaderDropzone"] button span {
        color: #ffffff !important;
    }

    [data-testid="stFileUploaderDropzone"] small {
        color: #333333 !important;
    }

    /* Submit Complaint Button */
    div.stButton > button {
        width: 100% !important;
        min-height: 55px !important;
        background-color: #16834a !important;
        color: #ffffff !important;
        font-size: 22px !important;
        font-weight: 700 !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 12px 20px !important;
    }

    div.stButton > button p {
        color: #ffffff !important;
        font-size: 22px !important;
        font-weight: 700 !important;
    }

    div.stButton > button:hover {
        background-color: #116b3b !important;
        color: #ffffff !important;
    }

    </style>
    """, unsafe_allow_html=True)

    # Page Heading
    st.title("📝 Submit a Complaint")

    st.write(
        "Report a cleanliness issue in your area "
        "and help make Pakistan cleaner."
    )

    st.divider()

    # Location Details
    st.subheader("📍 Location Details")

    city = st.selectbox(
        "Select City",
        ["Karachi"]
    )

    zone = st.selectbox(
        "Select Zone",
        ["Select Zone", "Malir", "Korangi", "Orangi"]
    )

    st.divider()

    # Photo Upload
    st.subheader("📸 Upload a Photo")

    image = st.file_uploader(
        "Upload a picture of the garbage or dirty area",
        type=["jpg", "jpeg", "png"]
    )

    if image is not None:
        st.image(
            image,
            caption="Uploaded Complaint Photo",
            use_container_width=True
        )

    st.divider()

    # Problem Description
    st.subheader("📝 Describe the Problem")

    description = st.text_area(
        "Write details about the cleanliness issue",
        placeholder="Describe the cleanliness problem...",
        height=130
    )

    st.divider()

    # Submit Button
    if st.button(
        "Submit Complaint",
        use_container_width=True
    ):

        if zone == "Select Zone":
            st.error("Please select your zone.")

        elif image is None:
            st.error("Please upload a photo first.")

        elif not description.strip():
            st.error("Please describe the problem.")

        else:
            st.success(
                "Complaint details received successfully!"
            )

            st.info(
                f"City: {city}\n\n"
                f"Zone: {zone}\n\n"
                "Ready for backend integration."
            )
