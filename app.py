import os
import requests
import streamlit as st
from datetime import datetime

creator_name = "Mohan Teja"

@st.cache_data
def load_knowledge():
    knowledge = ""
    folder = "knowledge"

    if not os.path.exists(folder):
        os.makedirs(folder)

    for filename in os.listdir(folder):
        if filename.endswith(".txt"):
            filepath = os.path.join(folder, filename)

            with open(filepath, "r", encoding="utf-8") as file:
                knowledge += f"\n\n--- {filename} ---\n"
                knowledge += file.read()

    return knowledge

knowledge = load_knowledge()

st.set_page_config(
    page_title="Teja AI",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Teja AI")
st.caption(f"Created by {creator_name}")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask me anything...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Current Date, Time, Day
    now = datetime.now()
    current_time = now.strftime("%I:%M %p")
    current_date = now.strftime("%d %B %Y")
    current_day = now.strftime("%A")
    current_year = now.strftime("%Y")
    current_month = now.strftime("%B")

    prompt = f"""
You are Teja AI, a highly intelligent personal assistant.

Creator: {creator_name}

Current Information:
- Date: {current_date}
- Time: {current_time}
- Day: {current_day}
- Month: {current_month}
- Year: {current_year}

Rules:
- If asked "Who created you?", reply exactly:
  "I was created by {creator_name}."
- If asked about today's date, current time, day, month, or year,
  always use the current information provided above.
- Answer clearly, accurately, and naturally.
- Use the knowledge below whenever relevant.

Knowledge:
{knowledge}

Question:
{user_input}

Answer:
"""

    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3",
                "prompt": prompt,
                "stream": False
            }
        )

        data = response.json()
        answer = data.get("response", data.get("error", "Unknown error occurred."))

    except Exception as e:
        answer = f"Connection Error: {e}"

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.markdown(answer)