import streamlit as st
import requests

# -----------------------------
# Chat History
# -----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Mini Agent AI",
    page_icon="🤖",
    layout="centered"
)

# -----------------------------
# Title
# -----------------------------
st.title("🤖 Mini Agent AI")

st.write("Ask me something!")

# -----------------------------
# Display Chat History
# -----------------------------
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])
        
# -----------------------------
# Chat Input
# -----------------------------
user_message = st.chat_input("Type your message...")

if user_message:
    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    if user_message.strip() == "":
        st.warning("Please enter a message.")

    else:

        url = "http://127.0.0.1:8000/chat"

        payload = {
            "message": user_message
        }

        try:

            response = requests.post(
                url,
                json=payload,
                timeout=10
            )

            if response.status_code == 200:

                data = response.json()

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": data["response"]
                    }
                )

                st.rerun()

            else:

                st.error(
                    f"Backend returned Status Code {response.status_code}"
                )

        except requests.exceptions.ConnectionError:

            st.error(
                "❌ Cannot connect to the backend.\n\n"
                "Make sure FastAPI is running."
            )

        except requests.exceptions.Timeout:

            st.error(
                "⏳ Request timed out."
            )

        except Exception as e:

            st.error(f"Unexpected Error:\n{e}")