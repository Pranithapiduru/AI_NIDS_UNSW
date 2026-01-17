import streamlit as st
import pandas as pd
import joblib
import os
import sys

# -------------------------------------------------
# Add project root to Python path
# -------------------------------------------------
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# -------------------------------------------------
# Project imports
# -------------------------------------------------
from config import CLEAN_FILE, MODEL_FILE
from utils.packet_simulator import generate_packet
from utils.explanation import explain_basic, explain_ai_style
from dashboard.detection import get_status

# -------------------------------------------------
# Page configuration
# -------------------------------------------------
st.set_page_config(
    page_title="AI-Based Network Intrusion Detection System",
    layout="wide"
)

# -------------------------------------------------
# Sidebar
# -------------------------------------------------
with st.sidebar:
    st.markdown("## 1. Settings")

    st.text_input(
        "AI API Key (optional)",
        type="password",
        placeholder="(Not required for demo)"
    )

    st.markdown("---")
    st.markdown("## 2. Model Training")

    if os.path.exists(CLEAN_FILE):
        df_sidebar = pd.read_csv(CLEAN_FILE)
        st.success(f"Dataset Loaded: {len(df_sidebar)} rows")
    else:
        st.warning("Dataset not processed yet")

    train_clicked = st.button("Train Model Now")

# -------------------------------------------------
# Main title
# -------------------------------------------------
st.markdown(
    "<h1 style='margin-bottom:0;'>AI-Based Network Intrusion Detection System</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='color:gray;'>"
    "<b>Student Project:</b> This system uses <b>Random Forest</b> to detect network intrusions "
    "and an <b>AI-style analyst module</b> to explain packet behavior."
    "</p>",
    unsafe_allow_html=True
)

st.markdown("## 3. Threat Analysis Dashboard")

# -------------------------------------------------
# Train model
# -------------------------------------------------
if train_clicked:
    from models.train_model import train_model
    with st.spinner("Training model..."):
        train_model()
    st.success("Model training completed successfully!")

# -------------------------------------------------
# Load model
# -------------------------------------------------
if not os.path.exists(MODEL_FILE):
    st.info("Waiting for model training. Click 'Train Model Now' in the sidebar.")
    st.stop()

model = joblib.load(MODEL_FILE)

# -------------------------------------------------
# Packet simulation section
# -------------------------------------------------
st.markdown(
    "<div style='background-color:#eef6ff;padding:10px;border-radius:6px;'>"
    "Pick a random packet from the dataset to simulate live network traffic."
    "</div>",
    unsafe_allow_html=True
)

st.write("")

if st.button("📡 Capture Random Packet"):
    df = pd.read_csv(CLEAN_FILE)
    feature_names = df.drop("label", axis=1).columns

    packet = generate_packet(feature_names)
    packet_df = pd.DataFrame([packet])

    # ---------------- Packet info ----------------
    st.subheader("Packet Header Info")
    st.dataframe(packet_df, use_container_width=True)

    # ---------------- Prediction ----------------
    prediction = model.predict(packet_df)[0]
    status = get_status(prediction)

    st.subheader("AI Detection Result")
    if prediction == 0:
        st.success(f"STATUS: {status}")
    else:
        st.error(f"STATUS: {status}")

    # ---------------- AI Analyst ----------------
    st.subheader("Ask AI Analyst")

    # Basic explanation
    st.info(explain_basic(prediction))

    # AI-style detailed explanation
    st.subheader("Detailed AI Explanation")

    ai_text = explain_ai_style(packet_df, prediction)
    st.markdown(ai_text, unsafe_allow_html=True)
