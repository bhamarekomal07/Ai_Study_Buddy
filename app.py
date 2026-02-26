import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader

# 1. Load Secrets Securely
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# 2. Configure Gemini (Using the Lite model for free tier)
if API_KEY:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel('gemini-2.5-flash-lite')
else:
    st.error("API Key not found! Please check your .env file.")

# --- App UI ---
st.set_page_config(page_title="AI Study Buddy", page_icon="🎓")
st.title("🎓 AI Study Buddy")


# Sidebar for feature selection
with st.sidebar:
    st.header("Study Mode")
    task = st.selectbox("Action:", ["Explain Simply", "Summarize", "Quiz Me"])

# Text Input
user_text = st.text_area("Paste your notes here:", height=200)

if st.button("Generate"):
    if user_text:
        with st.spinner("AI is working..."):
            # Custom Prompts
            prompts = {
                "Explain Simply": f"Explain this like I'm 10 years old: {user_text}",
                "Summarize": f"Give me the key takeaways in bullet points: {user_text}",
                "Quiz Me": f"Create 3 multiple choice questions based on: {user_text}"
            }
            
            try:
                response = model.generate_content(prompts[task])
                st.subheader("Result")
                st.write(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter some text first.")