"""Step 4: Streamlit UI — upload PDFs, ask questions, see cited sources."""
import streamlit as st
from ingest import extract_pages, chunk_pages
from store import add_chunks
from qa import answer

st.set_page_config(page_title="Health Record Copilot", page_icon="🩺")
st.title("🩺 Health Record Copilot")
st.caption("Demo only: not for diagnosis or clinical decisions. Use synthetic data.")

with st.sidebar:
    patient_id = st.text_input("Patient ID", value="patient-001")
    files = st.file_uploader("Upload medical PDFs", type="pdf", accept_multiple_files=True)
    if st.button("Index documents", disabled=not files):
        total = 0
        for f in files:
            pages = extract_pages(f.getvalue())
            if not pages:
                st.warning(f"{f.name}: no text found (scanned PDF? OCR comes in a later phase).")
                continue
            chunks = chunk_pages(pages, f.name, patient_id)
            add_chunks(chunks)
            total += len(chunks)
        st.success(f"Indexed {total} chunks for {patient_id}")

question = st.text_input(
    "Ask about this patient's records",
    placeholder="What was the latest HbA1c value?",
)
if question:
    with st.spinner("Searching records..."):
        reply, hits = answer(question, patient_id)
    st.markdown(reply)
    if hits:
        st.subheader("Sources")
        for i, h in enumerate(hits, start=1):
            with st.expander(f"[{i}] {h['doc_name']} · page {h['page']} · {h['section']}"):
                st.text(h["text"])
