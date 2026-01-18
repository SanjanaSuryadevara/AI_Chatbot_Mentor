
import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

st.set_page_config(page_title="AI Chatbot Mentor", page_icon="🤖")

MODULES = [
    "Python",
    "SQL",
    "Power BI",
    "Exploratory Data Analysis (EDA)",
    "Machine Learning (ML)",
    "Deep Learning (DL)",
    "Generative AI (Gen AI)",
    "Agentic AI",
]

def system_prompt(module):
    return f"""
You are an AI mentor specialized ONLY in {module}.

RULES:
- Answer ONLY questions related to {module}.
- If a question is outside this domain, respond EXACTLY with:
  "Sorry, I don’t know about this question. Please ask something related to the selected module."
- Be clear, structured, and educational.
"""

st.title("🤖 AI Chatbot Mentor")
st.write("Please select a learning module to begin.")

module = st.selectbox("📌 Select Module", MODULES)

if "chat_history" not in st.session_state or st.session_state.get("active_module") != module:
    st.session_state.chat_history = []
    st.session_state.active_module = module

model = genai.GenerativeModel("gemini-2.5-flash")

user_input = st.text_input("Ask your question")

if st.button("Send") and user_input:
    conversation = system_prompt(module) + "\n"
    for role, msg in st.session_state.chat_history:
        conversation += f"{role}: {msg}\n"
    conversation += f"User: {user_input}"

    response = model.generate_content(conversation)
    reply = response.text.strip()

    st.session_state.chat_history.append(("User", user_input))
    st.session_state.chat_history.append(("AI", reply))

for role, msg in st.session_state.chat_history:
    st.markdown(f"**{role}:** {msg}")

if st.session_state.chat_history:
    chat_text = "\n".join([f"{r}: {m}" for r, m in st.session_state.chat_history])
    st.download_button("📥 Download Conversation", chat_text, "chat_history.txt")
