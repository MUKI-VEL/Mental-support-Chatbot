import streamlit as st
from groq import Groq
import os

# -----------------------------------
# API KEY CHECK
# -----------------------------------

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("Groq API key not found. Please set GROQ_API_KEY.")
    st.stop()

client = Groq(api_key=GROQ_API_KEY)

# -----------------------------------
# SESSION STATE INIT
# -----------------------------------

if "conversation_history" not in st.session_state:
    st.session_state["conversation_history"] = [
        {
            "role": "system",
            "content": "You are a calm, empathetic, supportive mental health assistant."
        }
    ]

# -----------------------------------
# APP TITLE
# -----------------------------------

st.title("🧠 Mental Health Support Agent")

# -----------------------------------
# RESPONSE FUNCTION
# -----------------------------------

def generate_response(messages):
    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",   # ✅ Current supported model
            messages=messages,
            temperature=0.7,
            max_tokens=300,
        )

        return completion.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"

# -----------------------------------
# CHAT INPUT
# -----------------------------------

user_input = st.chat_input("Type your message...")

if user_input:
    # Add user message
    st.session_state["conversation_history"].append(
        {"role": "user", "content": user_input}
    )

    # Generate AI reply
    reply = generate_response(st.session_state["conversation_history"])

    # Add assistant reply
    st.session_state["conversation_history"].append(
        {"role": "assistant", "content": reply}
    )

# -----------------------------------
# DISPLAY CHAT
# -----------------------------------

for msg in st.session_state["conversation_history"]:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.write(msg["content"])