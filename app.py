from openai import OpenAI
import streamlit as st
from streamlit_js_eval import streamlit_js_eval
from user_info import UserInfo
from company_position import CompanyPosition
from chatbot_conversation import ChatbotConversation
from feedback_generator import FeedbackGenerator
st.set_page_config(page_title="OpenAI Streamlit Example", page_icon=":robot:", layout="wide")
st.title("Chatbot")

if "setup_complete" not in st.session_state:
    st.session_state["setup_complete"] = False

if "user_message_count" not in st.session_state:
    st.session_state["user_message_count"] = 0

if "feedback_shown" not in st.session_state:
    st.session_state["feedback_shown"] = False

if "messages" not in st.session_state:
    st.session_state["messages"] = []

if "chat_complete" not in st.session_state:
    st.session_state["chat_complete"] = False

def complete_setup():
    st.session_state["setup_complete"] = True

def show_feedback():
    st.session_state["feedback_shown"] = True

if not st.session_state["setup_complete"]:
    UserInfo(st.session_state).render()
    CompanyPosition(st.session_state).render()
    if st.button("Start Interview", on_click=complete_setup):
        st.write("Setup complete! Starting interview...")

if st.session_state.setup_complete and not st.session_state.feedback_shown and not st.session_state.chat_complete:
    st.info("""
        Start by introducing yourself.
        """, icon="👋")
    client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
    if "openai_model" not in st.session_state:
        st.session_state["openai_model"] = "gpt-4o-mini"
    ChatbotConversation(st.session_state, client).render()

if st.session_state.chat_complete and not st.session_state.feedback_shown:
    if st.button("Get Feedback", on_click=show_feedback):
        st.write("Fetching feedback...")

if st.session_state.feedback_shown:
    feedback_client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])
    FeedbackGenerator(st.session_state, feedback_client).render()