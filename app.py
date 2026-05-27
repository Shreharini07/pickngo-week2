import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="PickNGo AI Logistics",
    page_icon="🚚",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.main {
    background-color: #f8f9fa;
}

h1, h2, h3 {
    color: #FF6B00;
}

.hero {
    background: linear-gradient(135deg,#FF6B00,#ff9248);
    padding: 40px;
    border-radius: 20px;
    color: white;
    margin-bottom: 30px;
}

.feature-card {
    background: white;
    padding: 25px;
    border-radius: 20px;
    box-shadow: 0px 5px 20px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.08);
}

.stButton>button {
    background-color: #FF6B00;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 25px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("🚚 PickNGo AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Smart Packaging",
        "Delivery Intelligence",
        "AI Chat Support",
        "AI Dashboard"
    ]
)

# ---------------- HOME ---------------- #

if page == "Home":

    st.markdown("""
    <div class='hero'>
        <h1>🚚 PickNGo Smart Logistics AI Prototype</h1>
        <h3>AI-Powered Logistics Intelligence Platform</h3>
        <p>
        This prototype demonstrates how Artificial Intelligence and Machine Learning
        can improve logistics systems through automation, prediction, and smart delivery optimization.
        </p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class='feature-card'>
        <h3>📦 Smart Packaging Assistant</h3>
        <p>
        Predicts parcel size, volumetric weight, and recommends packaging solutions.
        </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='feature-card'>
        <h3>🚚 Delivery Intelligence</h3>
        <p>
        Predicts delivery delays and improves operational efficiency.
        </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='feature-card'>
        <h3>🤖 AI Chat Support</h3>
        <p>
        Provides instant customer support and shipment assistance.
        </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='feature-card'>
        <h3>📊 AI Analytics Dashboard</h3>
        <p>
        Displays operational insights and logistics analytics.
        </p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- PACKAGING ---------------- #

elif page == "Smart Packaging":

    st.title("📦 Smart Packaging Assistant")

    st.write("""
    This AI module predicts volumetric weight and recommends
    optimized packaging for safer transportation.
    """)

    col1, col2 = st.columns(2)

    with col1:
        length = st.number_input("Length (cm)", min_value=1.0)
        width = st.number_input("Width (cm)", min_value=1.0)

    with col2:
        height = st.number_input("Height (cm)", min_value=1.0)
        weight = st.number_input("Actual Weight (kg)", min_value=0.1)

    if st.button("Generate AI Suggestion"):

        volumetric_weight = (length * width * height) / 5000

        if volumetric_weight < 5:
            box = "Small Box"
        elif volumetric_weight < 15:
            box = "Medium Box"
        else:
            box = "Large Box"

        st.success(f"📦 Recommended Package: {box}")

        st.metric(
            "Volumetric Weight",
            f"{volumetric_weight:.2f} kg"
        )

        st.info(
            f"""
            🤖 AI Recommendation:
            Use {box} for efficient transportation,
            optimized storage usage, and reduced packaging waste.
            """
        )

# ---------------- DELIVERY ---------------- #

elif page == "Delivery Intelligence":

    st.title("🚚 Delivery Intelligence")

    st.write("""
    AI-based delivery intelligence helps predict delivery delays
    and improves logistics efficiency.
    """)

    distance = st.slider("Delivery Distance (km)", 1, 100, 10)

    traffic = st.selectbox(
        "Traffic Level",
        ["Low", "Medium", "High"]
    )

    weather = st.selectbox(
        "Weather Condition",
        ["Clear", "Rainy", "Storm"]
    )

    priority = st.selectbox(
        "Delivery Priority",
        ["Normal", "Urgent"]
    )

    if st.button("Predict Delivery Status"):

        eta = distance * 5

        if traffic == "High":
            eta += 30

        if weather == "Rainy":
            eta += 20

        if weather == "Storm":
            eta += 40

        if priority == "Urgent":
            eta -= 10

        if eta < 60:
            risk = "Low Delay Risk"
        elif eta < 120:
            risk = "Moderate Delay Risk"
        else:
            risk = "High Delay Risk"

        st.metric(
            "Estimated Delivery Time",
            f"{eta} mins"
        )

        st.warning(f"⚠️ {risk}")

        st.success("""
        🤖 AI analyzed traffic conditions, weather,
        and delivery priority to estimate delivery performance.
        """)

# ---------------- CHATBOT ---------------- #

elif page == "AI Chat Support":

    st.title("🤖 PickNGo AI Chat Support")

    st.write("""
    AI-powered chatbot system for customer support,
    tracking assistance, and FAQ automation.
    """)

    query = st.text_input("Ask your logistics question")

    if st.button("Get AI Response"):

        query = query.lower()

        if "track" in query:
            response = """
            📦 Your parcel is currently in transit
            and expected to arrive tomorrow.
            """

        elif "price" in query:
            response = """
            💰 Shipping prices start from ₹45
            depending on parcel dimensions and delivery distance.
            """

        elif "pickup" in query:
            response = """
            🚚 Pickups are available between
            9 AM and 8 PM across active service locations.
            """

        elif "delay" in query:
            response = """
            ⚠️ Weather conditions may cause slight delays today.
            """

        else:
            response = """
            🤖 Thank you for contacting PickNGo AI Support.
            Our support system will assist you shortly.
            """

        st.success(response)

# ---------------- DASHBOARD ---------------- #

elif page == "AI Dashboard":

    st.title("📊 AI Logistics Dashboard")

    st.write("""
    Real-time analytics dashboard for smart logistics monitoring.
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Deliveries", "1,250")

    with col2:
        st.metric("On-Time Delivery", "96.4%")

    with col3:
        st.metric("AI Efficiency Score", "89%")

    data = pd.DataFrame({
        "City": ["Chennai", "Bangalore", "Hyderabad"],
        "Deliveries": [450, 380, 420]
    })

    fig = px.bar(
        data,
        x="City",
        y="Deliveries",
        title="City-wise Delivery Volume"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    ### 🚀 Future AI Roadmap

    - Smart Route Optimization  
    - Delivery Delay Prediction  
    - AI Parcel Damage Detection  
    - Smart Delivery Clustering  
    - AI Warehouse Automation  
    - Predictive Logistics Analytics  
    """)