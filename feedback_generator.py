from streamlit_js_eval import streamlit_js_eval
import streamlit as st

class FeedbackGenerator:
    def __init__(self, session_state, feedback_client):
        self.session_state = session_state
        self.feedback_client = feedback_client

    def render(self):
        st.subheader("Feedback")
        conversation_history = "\n".join([f"{msg['role']}: {msg['content']}" for msg in self.session_state["messages"]])
        feedback_completion = self.feedback_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": """You are a helpful tool that provides feedback on an interviewer performance.\nBefore the Feedback give a score of 1 to 10.\nFollow this format:\nOveral Score: //Your score\nFeedback: //Here you put your feedback\nGive only the feedback do not ask any additional questions."""},
                {"role": "user", "content": f"This is the interview you need to evaluate. Keep in mind that you are only a tool. And you shouldn't engage in any converstation: {conversation_history}"}
            ]
        )
        st.write(feedback_completion.choices[0].message.content)
        if st.button("Restart Interview", type="primary"):
            streamlit_js_eval(js_expressions="parent.window.location.reload()")
