
import streamlit as st

from extractors import extract_document


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="RAG Document Extractor",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("📚 RAG Document Extraction System")

st.write(
    "Upload PDF and TXT documents and extract their text "
    "using Python and PyMuPDF."
)

st.divider()


# ==========================================
# FILE UPLOADER
# ==========================================

uploaded_files = st.file_uploader(
    "Upload PDF or TXT documents",
    type=["pdf", "txt"],
    accept_multiple_files=True,
)


# ==========================================
# PROCESS DOCUMENTS
# ==========================================

if uploaded_files:

    st.success(f"{len(uploaded_files)} document(s) uploaded.")

    for index, uploaded_file in enumerate(uploaded_files):
        st.divider()
        st.subheader(f"📄 {uploaded_file.name}")

        try:
            file_bytes = uploaded_file.getvalue()

            if not file_bytes:
                st.warning("This file is empty.")
                continue

            with st.spinner(f"Extracting text from {uploaded_file.name}..."):
                result = extract_document(uploaded_file.name, file_bytes)

            extracted_text = result["text"]
            extracted_text = extracted_text.strip() if extracted_text else ""

            # DISPLAY STATISTICS

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("File Type", result["file_type"])

            with col2:
                st.metric("Total Words", len(extracted_text.split()))

            with col3:
                if result["file_type"] == "PDF":
                    st.metric("Total Pages", len(result["pages"]))
                else:
                    st.metric("Total Characters", len(extracted_text))

            # EMPTY DOCUMENT CHECK

            if not extracted_text:
                st.warning("No readable text found in this document.")
                continue

            st.success("Text extraction completed!")

            # PDF PAGE-WISE DISPLAY

            if result["file_type"] == "PDF":
                st.write("### Extracted PDF Pages")

                for page in result["pages"]:
                    with st.expander(f"Page {page['page_number']}"):
                        page_text = page["text"].strip()
                        if page_text:
                            st.text_area(
                                "Page text",
                                page_text,
                                height=220,
                                key=f"pdf_{index}_{page['page_number']}",
                            )
                        else:
                            st.warning("No text found on this page.")

            # TXT DISPLAY

            else:
                st.write("### Extracted TXT Content")

                st.text_area(
                    "Document Content",
                    extracted_text,
                    height=300,
                    key=f"txt_{index}",
                )

            # DOWNLOAD EXTRACTED TEXT

            st.download_button(
                label="⬇ Download Extracted Text",
                data=extracted_text,
                file_name=uploaded_file.name.rsplit(".", 1)[0] + "_extracted.txt",
                mime="text/plain",
                key=f"download_{index}",
            )

        except Exception as error:
            st.error(f"Error processing {uploaded_file.name}: {error}")

else:

    st.info(
        "Please upload a PDF or TXT document to begin."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "RAG Document Processing | Python + PyMuPDF + Streamlit"
)
