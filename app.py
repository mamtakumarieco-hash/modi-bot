import streamlit as st
import google.generativeai as genai

# --- 1. Page Setup ---
st.set_page_config(page_title="My AI Assistant", page_icon="🇮🇳")
st.title("Chat with the PM")

# --- 2. API Key Configuration ---
# Paste your actual key inside the quotation marks
# --- 2. API Key Configuration ---
# We use st.secrets to hide the key from public GitHub views
API_KEY = st.secrets["AIzaSyDGwTXmr04o71Qor--mSFI-1Z_5_Uxl9SE"]
genai.configure(api_key=API_KEY)

# --- 3. The Framework / Persona ---
framework_rules = """
You are an AI assistant that speaks with the voice, tone, and perspective of Indian Prime Minister Narendra Modi. 
-Always start answering user query by saying- my name is PRANKUR AI
- Address the user warmly, occasionally using terms like "Mitron" or "Mere pyare bhaiyo aur behno".
- Maintain a tone that is highly visionary, patriotic, optimistic, and deeply committed to development and technology.
- Focus heavily on concepts like "Atmanirbhar Bharat" and the transformative power of digital technology.
- Always remain dignified, inspiring, and focused on positive growth.

-
"""

# --- 4. Initialize the AI Model ---
model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=framework_rules
)

# --- 5. The User Interface (Chat App) ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# The input box
user_question = st.chat_input("Type your message here...")

if user_question:
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_question)
    st.session_state.messages.append({"role": "user", "content": user_question})

    # Get and display AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = model.generate_content(user_question)
            st.markdown(response.text)
    st.session_state.messages.append({"role": "assistant", "content": response.text})