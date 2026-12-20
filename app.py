
import streamlit as st
from citizen import show_complaint_form

st.set_page_config(
    page_title="Safai Agent",
    page_icon="🧹",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

.stApp {
    background: linear-gradient(180deg,#f5faf7,#eaf5ee);
    color: #17352c;
}
#MainMenu, footer, header {visibility:hidden;}
.block-container {max-width:1160px;padding-top:2rem;}
.hero {
    background:linear-gradient(120deg,#103f32,#17664a,#239568);
    padding:48px 40px;border-radius:25px;color:white;
    margin:25px 0;
}
.hero h1 {color:white;font-size:clamp(2rem,4vw,3.4rem);}
.hero p {color:#e0f4e9;font-size:1.05rem;line-height:1.7;}
.brand {font-size:25px;font-weight:800;color:#123d30;}
.card {
    background:white;border:1px solid #e0eee6;
    border-radius:18px;padding:22px;min-height:155px;
    box-shadow:0 8px 24px rgba(24,75,53,.05);
}
.card h3 {color:#1a4435;}
.card p {color:#6a8177;font-size:14px;}
.section {font-size:25px;font-weight:800;color:#173d31;margin-top:30px;}
div.stButton>button {
    border-radius:12px;min-height:45px;
    font-weight:700;border:1px solid #cce5d5;
    color:#14583b;background:white;
}
div.stButton>button:hover {
    background:#e5f6ec;border-color:#239568;
}
.footer {
    text-align:center;
    color:#789087;
    border-top:1px solid #dcebe2;
    margin-top:40px;
    padding-top:20px;
}

/* Dashboard metric visibility */
[data-testid="stMetricLabel"] {
    color: #17352c !important;
    opacity: 1 !important;
}

[data-testid="stMetricValue"] {
    color: #17352c !important;
    opacity: 1 !important;
}

[data-testid="stMetricDelta"] {
    color: #426b58 !important;
}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "home"

def go_to(page):
    st.session_state.page = page
    st.rerun()

st.markdown(
    '<div class="brand">🧹 Safai Agent '
    '<span style="font-size:12px;color:#719084;">| CLEANER COMMUNITIES</span></div>',
    unsafe_allow_html=True
)

if st.session_state.page != "home":
    if st.button("← Back to Home"):
        go_to("home")

if st.session_state.page == "home":

    st.markdown("""
    <div class="hero">
        <h1>A Cleaner Pakistan Starts With Your Report.</h1>
        <p>Report cleanliness problems in your area and help
        your community move towards a healthier environment.</p>
        🌱 SMART CLEANLINESS MANAGEMENT
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section">What would you like to do?</div>',
                unsafe_allow_html=True)
    st.write("Choose a service to get started.")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
            <h3>📸 Report an Issue</h3>
            <p>Upload a photo of garbage or an unclean place
            and describe the problem.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Submit a Complaint →", use_container_width=True):
            go_to("complaint")

    with c2:
        st.markdown("""
        <div class="card">
            <h3>🔎 Track a Complaint</h3>
            <p>Check the progress of a cleanliness complaint
            using its complaint ID.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Track Complaint →", use_container_width=True):
            go_to("tracking")

    with c3:
        st.markdown("""
        <div class="card">
            <h3>📊 Admin Dashboard</h3>
            <p>Monitor reported issues and cleanliness
            management activities.</p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("Open Dashboard →", use_container_width=True):
            go_to("admin_login")

    st.markdown('<div class="section">How Safai Agent Works</div>',
                unsafe_allow_html=True)

    a, b, c, d = st.columns(4)
    for col, number, heading, detail in [
        (a, "01", "Report", "Share a photo and details."),
        (b, "02", "Review", "Review and categorize the issue."),
        (c, "03", "Resolve", "Cleaning team addresses the issue."),
        (d, "04", "Verify", "Confirm cleanup with a photo.")
    ]:
        with col:
            st.markdown(f"""
            <div class="card">
                <h2 style="color:#239568;">{number}</h2>
                <h3>{heading}</h3>
                <p>{detail}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("""
    <div class="footer">
        🧹 <b>Safai Agent</b> · Built for a cleaner tomorrow
        <br>Some features are under development.
    </div>
    """, unsafe_allow_html=True)

elif st.session_state.page == "admin_login":

    st.markdown(
        '<div class="section">Admin Sign In</div>',
        unsafe_allow_html=True
    )

    st.write("Sign in to access the Safai Agent Admin Dashboard.")

    st.markdown("""
    <style>
    [data-testid="stWidgetLabel"] p {
        color: #17352c !important;
        font-weight: 600 !important;
    }
    </style>
    """, unsafe_allow_html=True)

    email = st.text_input("Admin Email", placeholder="Enter your email")

    show_password = st.checkbox("Show password")

    password = st.text_input(
        "Password",
        type="default" if show_password else "password",
        placeholder="Enter your password"
    )

    if st.button("Sign In", use_container_width=True):
        if not email.strip() or not password:
            st.error("Please enter your email and password.")
        else:
            st.info("Authentication will be connected with the backend.")


elif st.session_state.page == "complaint":
    st.markdown('<div class="section">📝 Submit a Complaint</div>',
                unsafe_allow_html=True)
    st.write("Share details of the cleanliness issue in your area.")
    show_complaint_form()


elif st.session_state.page == "tracking":

    st.markdown(
        '<div class="section">Track Your Complaint</div>',
        unsafe_allow_html=True
    )

    st.write("Enter your Complaint ID to check its current status.")

    st.markdown("""
    <div class="card">
        <h3>Complaint Status Checker</h3>
        <p>Track your reported cleanliness issue easily.</p>
    </div>
    """, unsafe_allow_html=True)

    complaint_id = st.text_input(
        "Enter Complaint ID",
        placeholder="Example: SAF-0001"
    )

    if st.button("Track Complaint", use_container_width=True):

        if not complaint_id.strip():
            st.error("Please enter your Complaint ID.")

        else:
            complaints = st.session_state.get("complaints", [])
            found = None

            for complaint in complaints:
                if complaint["id"] == complaint_id.strip().upper():
                    found = complaint
                    break

            if found:
                st.success("Complaint found!")
                st.write(f"**Complaint ID:** {found['id']}")
                st.write(f"**City:** {found['city']}")
                st.write(f"**Zone:** {found['zone']}")
                st.write(f"**Description:** {found['description']}")
                st.write(f"**Status:** {found['status']}")

            else:
                st.error("Complaint not found. Please check your ID.")




elif st.session_state.page == "dashboard":

    st.markdown(
        '<div class="section">Admin Dashboard</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Monitor cleanliness complaints and review "
        "community reporting activity."
    )

    st.markdown("""
    <div class="card">
        <h3>Complaint Overview</h3>
        <p>Summary of cleanliness reports across selected areas.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    complaints = st.session_state.get("complaints", [])

    total_complaints = len(complaints)

    pending_complaints = sum(
        1 for complaint in complaints
        if complaint["status"].lower() == "pending"
    )

    resolved_complaints = sum(
        1 for complaint in complaints
        if complaint["status"].lower() == "resolved"
    )
    x, y, z = st.columns(3)

    x.metric("Total Complaints", total_complaints)
    y.metric("Pending Reports", pending_complaints)
    z.metric("Resolved Reports", resolved_complaints)
    st.write("")

    st.markdown("### Area Monitoring")

    a, b, c = st.columns(3)

    a.metric("Malir", "—")
    b.metric("Korangi", "—")
    c.metric("Orangi", "—")

    st.info(
        "Live complaint statistics and AI analysis "
        "will be available after backend integration."
    )
