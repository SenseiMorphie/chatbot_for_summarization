import streamlit as st
from dotenv import load_dotenv
from summarizer import summarize_text
from file_utils import read_file

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Text Summarizer",
    layout="wide"
)

# --- Custom Black Theme ---
st.markdown("""
<style>
body {
    background-color: #0e1117;
    color: white;
}
.stTextArea textarea {
    background-color: #1e1e1e !important;
    color: white !important;
}
.stButton>button {
    background-color: black;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

st.title("AI Text Summarization Chatbot")

# --- Session Memory ---
if "history" not in st.session_state:
    st.session_state.history = []

# --- Input Section ---
uploaded_file = st.file_uploader("Upload a file (.txt, .md, .pdf)")
user_input = st.text_area("Or paste your text here")

text = ""

if uploaded_file:
    text = read_file(uploaded_file)

elif user_input:
    text = user_input

# --- Summarize Button ---
if st.button("Summarize"):
    if text.strip() == "":
        st.warning("Please provide input text.")
    else:
        try:
            summary = summarize_text(text)

            # Store in memory
            st.session_state.history.append({
                "input": text,
                "summary": summary
            })

            st.subheader("Summary")
            st.write(summary)

        except Exception as e:
            st.error(f"Error: {str(e)}")

# --- Display History ---
if st.session_state.history:
    st.subheader("Previous Summaries")

    for i, item in enumerate(reversed(st.session_state.history)):
        st.markdown(f"**Input {len(st.session_state.history)-i}:**")
        st.write(item["input"][:300] + "...")

        st.markdown("**Summary:**")
        st.write(item["summary"])

        st.markdown("---")