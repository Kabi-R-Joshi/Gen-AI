import streamlit as st
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import ( HumanMessage, AIMessage, SystemMessage)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="My AI Assistant",
    page_icon="🤖",
    layout="wide"
)


# LOAD ENVIRONMENT VARIABLES 

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()


#  LOAD CSS FILE 

css_file = Path(__file__).parent / "style.css"

with open(css_file, "r", encoding="utf-8") as f:
    css = f.read()

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)


# MODEL INITIALIZATION

model = ChatGroq(
    model="openai/gpt-oss-120b",
    groq_api_key=api_key
)


# SESSION STATE 

if "chat_history" not in st.session_state:

    st.session_state.chat_history = [
        SystemMessage(
            content="You are a helpful AI assistant."
        )
    ]


# SIDEBAR 
with st.sidebar:

    st.markdown("## My AI Assistant")

    st.divider()

    # New Chat
    if st.button("➕ New Chat", use_container_width=True):

        st.session_state.chat_history = [
            SystemMessage(
                content="You are a helpful AI assistant."
            )
        ]

        st.rerun()

    st.divider()

    # Clear Conversation
    if st.button("🗑️ Clear Conversation", use_container_width=True):

        st.session_state.chat_history = [
            SystemMessage(
                content="You are a helpful AI assistant."
            )
        ]

        st.rerun()


# MAIN HEADER
st.markdown(
    '<div class="main-title">My AI Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Ask anything. Learn anything. Explore.'
    '</div>',
    unsafe_allow_html=True
)


# DISPLAY CHAT HISTORY 

for message in st.session_state.chat_history:

    if isinstance(message, SystemMessage):
        continue

    if isinstance(message, HumanMessage):

        with st.chat_message("user", avatar="👤"):
            st.markdown(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(message.content)


# USER INPUT

user_input = st.chat_input("Message your AI assistant...")


if user_input:

    # Save user message
    st.session_state.chat_history.append(
        HumanMessage(content=user_input)
    )

    # Display user message
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner("Thinking..."):

            try:

                result = model.invoke(
                    st.session_state.chat_history
                )

                st.markdown(result.content)

                # Save AI response
                st.session_state.chat_history.append(
                    AIMessage(content=result.content)
                )

            except Exception as e:

                st.error(f"Something went wrong: {e}")
