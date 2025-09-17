
class ChatbotConversation: 
    def __init__(self, session_state, client):
        self.session_state = session_state
        self.client = client

    def setup_system_message(self):
        if not self.session_state.get("messages"):
            self.session_state["messages"] = [{
                "role": "system",
                "content": (
                    f"You are an HR executive that interviews an interviewee called {self.session_state['name']} "
                    f"with experience {self.session_state['experience']} and skills {self.session_state['skills']}. "
                    f"You should interview him for the position {self.session_state['level']} {self.session_state['position']} "
                    f"at the company {self.session_state['company']}"
                )
            }]
    def show_feedback(self):
        self.session_state["feedback_shown"] = True

    def render(self):
        import streamlit as st
        self.setup_system_message()
        for message in self.session_state["messages"]:
            if message["role"] != "system":
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
        if self.session_state["user_message_count"] < 2:
            if prompt := st.chat_input("Your answer.", max_chars=500):
                self.session_state["messages"].append({"role": "user", "content": prompt})
                with st.chat_message("user"):
                    st.markdown(prompt)
                if self.session_state["user_message_count"] < 1:
                    with st.chat_message("assistant"):
                        stream = self.client.chat.completions.create(
                            model=self.session_state["openai_model"],
                            messages=[
                                {"role": m["role"], "content": m["content"]}
                                for m in self.session_state["messages"]
                            ],
                            stream=True,
                        )
                        response = st.write_stream(stream)
                    self.session_state["messages"].append({"role": "assistant", "content": response})
                self.session_state["user_message_count"] += 1
            if self.session_state["user_message_count"] >= 2:
                self.session_state["chat_complete"] = True
                
        
