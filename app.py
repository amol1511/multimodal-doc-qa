import streamlit as st
from ocr_utils import extract_text_from_file
from qa_utils import answer_query

st.title("📄 Multimodal Document QA")

uploaded_file = st.file_uploader("Upload a PDF or Image", type=["pdf", "png", "jpg", "jpeg"])

if uploaded_file:
    st.write("Processing document...")
    doc_text = extract_text_from_file(uploaded_file)
    st.text_area("Extracted Text", doc_text[:1000], height=200)

    question = st.text_input("Ask a question about this document:")
    if question:
        answer = answer_query(question, doc_text)
        st.write("### Answer")
        st.write(answer)
