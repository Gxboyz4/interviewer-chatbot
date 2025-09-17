class UserInfo:
    def __init__(self, session_state):
        self.session_state = session_state
        self._init_state()

    def _init_state(self):
        for key in ["name", "experience", "skills"]:
            if key not in self.session_state:
                self.session_state[key] = ""

    def render(self):
        import streamlit as st
        st.subheader('Personal information', divider="rainbow")
        self.session_state["name"] = st.text_input('Name', max_chars=30, value=self.session_state["name"], placeholder='Enter your name')
        self.session_state["experience"] = st.text_area(label='Experience', value=self.session_state["experience"], max_chars=200, placeholder='Describe your experience')
        self.session_state["skills"] = st.text_area(label='Skills', value=self.session_state["skills"], max_chars=150, placeholder='List your skills')
