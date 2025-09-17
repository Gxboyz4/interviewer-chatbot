class CompanyPosition:
    def __init__(self, session_state):
        self.session_state = session_state
        self._init_state()

    def _init_state(self):
        for key in ["level", "position", "company"]:
            if key not in self.session_state:
                self.session_state[key] = ""

    def render(self):
        import streamlit as st
        st.subheader('Company and position', divider="rainbow")
        col1, col2 = st.columns(2)
        with col1:
            self.session_state["level"] = st.radio(
                "Choose your level",
                options=['Junior', 'Mid-level', 'Senior'],
                index=['Junior', 'Mid-level', 'Senior'].index(self.session_state["level"]) if self.session_state["level"] in ['Junior', 'Mid-level', 'Senior'] else 0
            )
        with col2:
            self.session_state["position"] = st.selectbox(
                'Choose a position',
                ("Data Scientist", "Data Engineer", "ML Engineer", "BI Analyst", "Financial Analyst"),
                index=("Data Scientist", "Data Engineer", "ML Engineer", "BI Analyst", "Financial Analyst").index(self.session_state["position"]) if self.session_state["position"] in ("Data Scientist", "Data Engineer", "ML Engineer", "BI Analyst", "Financial Analyst") else 0
            )
        self.session_state["company"] = st.selectbox(
            'Choose a company',
            options=['Google', 'Amazon', 'Meta', 'Microsoft', 'Apple', 'LinkedIn', 'Other'],
            index=['Google', 'Amazon', 'Meta', 'Microsoft', 'Apple', 'LinkedIn', 'Other'].index(self.session_state["company"]) if self.session_state["company"] in ['Google', 'Amazon', 'Meta', 'Microsoft', 'Apple', 'LinkedIn', 'Other'] else 0
        )
