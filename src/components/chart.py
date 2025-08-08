class Chart:
    def __init__(self):
        pass

    def render_chart(self, data):
        import streamlit as st
        
        if data is not None and not data.empty:
            st.line_chart(data)
        else:
            st.warning("No data available to display the chart.")