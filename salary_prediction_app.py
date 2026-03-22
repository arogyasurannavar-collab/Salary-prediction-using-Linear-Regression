import streamlit as st
import pickle
import numpy as np

# Page Config
st.set_page_config(
    page_title="Salary Predictor",
    page_icon="💰",
    layout="centered"
)

# Custom CSS for Professional UI
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    background: -webkit-linear-gradient(#00c6ff, #0072ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.card {
    background-color: white;
    padding: 30px;
    border-radius: 15px;
    box-shadow: 0px 0px 15px rgba(0,0,0,0.1);
}
.footer {
    text-align:center;
    margin-top:40px;
    color: grey;
}
</style>
""", unsafe_allow_html=True)

# Load Model
model = pickle.load(open("models.pkl", "rb"))

# Sidebar
st.sidebar.title("📊 About App")
st.sidebar.info(
    """
    This ML app predicts **Salary**
    based on **Years of Experience**.
    
    Built using:
    - Machine Learning
    - Streamlit
    """
)

# Title
st.markdown('<p class="title">💰 Salary Prediction</p>', unsafe_allow_html=True)

# Card UI
st.markdown('<div class="card">', unsafe_allow_html=True)

st.subheader("Enter Details")

exp = st.slider(
    "Years of Experience",
    0.0, 20.0, 1.0
)

if st.button("🚀 Predict Salary"):

    prediction = model.predict(np.array([[exp]]))

    st.metric(
        label="Predicted Salary",
        value=f"₹ {prediction[0]:,.2f}"
    )

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown(
    '<p class="footer">Made with ❤️ using Streamlit</p>',
    unsafe_allow_html=True
)
