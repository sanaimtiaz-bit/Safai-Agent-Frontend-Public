
import streamlit as st


def show_complaint_form():
    
    st.markdown("""
    
/* Fix Photo Upload Area */
[data-testid="stFileUploaderDropzone"] {
    background-color: #ffffff !important;
    border: 2px dashed #16834a !important;
}

/* Upload Button */
[data-testid="stFileUploaderDropzone"] button {
    background-color: #16834a !important;
    color: #ffffff !important;
    border: none !important;
    font-size: 16px !important;
    font-weight: bold !important;
}

/* Upload Button Text */
[data-testid="stFileUploaderDropzone"] button span {
    color: #ffffff !important;
}

/* Upload Instructions */
[data-testid="stFileUploaderDropzone"] small,
[data-testid="stFileUploaderDropzone"] span {
    color: #333333 !important;
}

    <style>
    /* Description text */
    textarea {
        color: #1f2937 !important;
        background-color: #ffffff !important;
        caret-color: #1f2937 !important;
    }

    textarea::placeholder {
        color: #6b7280 !important;
        opacity: 1 !important;
    }

    /* Text area container */
    div[data-baseweb="textarea"] {
        background-color: #ffffff !important;
    }

    /* Photo uploader icon */
    [data-testid="stFileUploader"] svg {
        color: #16834a !important;
        fill: #16834a !important;
    }

    [data-testid="stFileUploader"] {
        color: #1f2937 !important;
    }
    </style>
    """, unsafe_allow_html=True)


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
        type=["jpg", "jpeg", "png"],
        help="Supported formats: JPG, JPEG, PNG"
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
        placeholder=(
            "Example: Garbage has not been collected "
            "from this area for several days..."
        ),
        height=130
    )

    st.divider()

    # Submit Complaint
    if st.button(
        "🚀 Submit Complaint",
        use_container_width=True
    ):

        if zone == "Select Zone":
            st.error("Please select your zone.")

        elif image is None:
            st.error("Please upload a photo first.")

        elif not description.strip():
            st.error("Please describe the cleanliness problem.")

        else:
            st.success("Complaint details received successfully!")

            st.info(
                f"City: {city}\n\n"
                f"Zone: {zone}\n\n"
                "Your complaint form is ready for backend integration."
            )
