import streamlit as st
from backend import get_explanation

# Page configuration
st.set_page_config(page_title="GEN AI Trainer", page_icon="🎓")

st.title("🎓 Friendly GEN AI Trainer")
st.write("Enter any topic below to get a simple, step-by-step explanation with a real-time example.")

# Take input from user
topic = st.text_input("Enter Your Topic:", placeholder="e.g., LangChain, RAG, Python Loops...")

# Generate answer on button click
if st.button("Explain"):
    if topic.strip():
        with st.spinner("Generating explanation..."):
            answer = get_explanation(topic)
            st.markdown(answer)
    else:
        st.warning("Please enter a topic first.")