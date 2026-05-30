from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pypdf import PdfReader
import streamlit as st

# ---------------------------
# Load Environment Variables
# ---------------------------

load_dotenv()

# ---------------------------
# Initialize LLM
# ---------------------------

llm = ChatGroq(
    model="llama-3.3-70b-versatile"
)

# ---------------------------
# Streamlit UI
# ---------------------------

st.title("📚 PDF Research Paper Summarizer")

st.write("Upload a research paper and ask questions about it.")

# ---------------------------
# PDF Upload
# ---------------------------

uploaded_file = st.file_uploader(
    "Upload Research Paper (PDF)",
    type="pdf"
)

# ---------------------------
# Process PDF
# ---------------------------

paper_text = ""

if uploaded_file is not None:

    pdf_reader = PdfReader(uploaded_file)

    for page in pdf_reader.pages:

        text = page.extract_text()

        if text:
            paper_text += text

    st.success("PDF uploaded successfully!")

    with st.expander("Preview Extracted Text"):
        st.write(paper_text[:2000])

# ---------------------------
# User Question
# ---------------------------

question = st.text_input(
    "Ask a question about the paper"
)

# ---------------------------
# Ask Button
# ---------------------------

if st.button("Ask"):

    if uploaded_file is None:

        st.warning("Please upload a PDF first.")

    elif not question:

        st.warning("Please enter a question.")

    else:

        prompt = f"""
You are a research paper assistant.

Use ONLY the information provided in the research paper below.

Research Paper:
{paper_text}

Question:
{question}

Provide a clear and accurate answer.
"""

        with st.spinner("Analyzing paper..."):

            response = llm.invoke(prompt)

        st.subheader("Answer")

        st.write(response.content)