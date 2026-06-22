import streamlit as st
from graph import graph
import os

# Set your API Key here or in .env

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
st.markdown("""
    <style>
    /* Gradient Background */
    .stApp {
        background: radial-gradient(circle at top left, #1a1a2e, #16213e);
        color: white;
    }
    
    /* Glassmorphism Card Style */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 15px !important;
        color: white !important;
        padding: 15px !important;
        box-shadow: 0 4px 15px rgba(0,0,0,0.3);
    }

    /* 3D Pressed Button Style */
    div.stButton > button {
        background: linear-gradient(145deg, #4e54c8, #8f94fb);
        border: none;
        border-radius: 50px;
        padding: 10px 30px;
        color: white;
        font-weight: bold;
        transition: transform 0.2s, box-shadow 0.2s;
        box-shadow: 0 10px 20px rgba(78, 84, 200, 0.3);
    }
    
    div.stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 15px 30px rgba(78, 84, 200, 0.5);
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("""
    <style>
    .stApp { background: #0f172a; color: white; }
    .css-1d391kg { background-color: #1e293b; } /* Sidebar color */
    .card { background: #1e293b; padding: 20px; border-radius: 15px; border: 1px solid #334155; }
    </style>
""", unsafe_allow_html=True)

# Sidebar Dashboard Navigation
with st.sidebar:
    st.title("🚀 Agent Control")
    page = st.radio("Navigation", ["Generate", "History", "Settings"])
    st.markdown("---")
    st.info("Status: Ready to write!")

# Main Logic
if page == "Generate":
    st.title("ASK ANYTHING")
    topic = st.text_input("Enter your topic:", placeholder="e.g., Future of Web Development...")
    
    if st.button("Generate", type="primary"):
        with st.spinner("Agent is researching and drafting..."):
            result = graph.invoke({"topic": topic})
            st.session_state['last_post'] = result["draft"] # Save to history
            st.markdown(f'<div class="card">{result["draft"]}</div>', unsafe_allow_html=True)

elif page == "History":
    st.title("📜 Post History")
    if 'last_post' in st.session_state:
        st.write(st.session_state['last_post'])
    else:
        st.warning("No posts generated yet.")

elif page == "Settings":
    st.title("⚙️ Configuration")
    st.text_input("Groq API Key", type="password")
    st.selectbox("Select Model", ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"])



