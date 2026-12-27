import streamlit as st

from db_service import initialize_database
from chatbot_chain import ask_question

st.set_page_config(
    page_title="AI Student Assistant",
    page_icon="🎓",
    layout="wide",
)

# =============================================
# DATABASE INITIALIZATION
# =============================================

initialize_database()

# =============================================
# CUSTOM CSS
# =============================================

st.markdown(
    """
    <style>
    .main-title {
        font-size: 38px;
        font-weight: 700;
        margin-bottom: 0.25rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# =============================================
# SIDEBAR
# =============================================

with st.sidebar:
    st.markdown(
        """
        <div>
        <h3>AI Student Assistant</h3>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    # =========================================
    # EXAMPLE QUESTIONS
    # =========================================

    st.subheader("💡 Example Questions")

    examples = [
        "What courses are available?",
        "What is the fee for Python?",
        "What is the duration of the Generative AI course?",
        "What is the eligibility for Data Science?",
        "What is the refund or institute policy?",
    ]

    selected_example = None
    for idx, example in enumerate(examples):
        if st.button(example, key=f"example_{idx}", use_container_width=True):
            selected_example = example

# =============================================
# MAIN CHAT UI
# =============================================

st.markdown('<div class="main-title">AI Student Assistant</div>', unsafe_allow_html=True)
st.caption("Ask about courses, fees, duration, eligibility, syllabus, or institute policies.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt_input = st.chat_input("Ask a question about courses or policies...")
question = selected_example or prompt_input

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = ask_question(question)
            except Exception as e:
                answer = (
                    "Sorry, something went wrong while processing your question. "
                    f"Details: {e}"
                )

        st.markdown(answer)

    # =========================================
    # SAVE AI RESPONSE
    # =========================================

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
        }
    )