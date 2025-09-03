import streamlit as st
from utils.rag_engine import load_pdf_and_create_index, get_query_engine
import os

st.title("🛡️ CIS Benchmark Command Generator")

uploaded_file = st.file_uploader("Upload a CIS PDF file", type="pdf")
question = st.text_input("Ask a security question:")

if uploaded_file:
    pdf_path = "./pdfs/" + uploaded_file.name
    os.makedirs("./pdfs", exist_ok=True)
    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"Uploaded {uploaded_file.name}")
    index = load_pdf_and_create_index("./pdfs")
    if index is None:
        st.error("Failed to create index. Check your API key or configuration.")
        st.stop()

    query_engine = get_query_engine(index)

    if question:
        with st.spinner("Thinking..."):
            response = query_engine.query(question)
        st.markdown("### 💬 Response:")
        st.code(str(response), language='bash')