
import pymupdf


# ==========================================
# 1. PDF TEXT EXTRACTION USING PYMUPDF
# ==========================================

def extract_pdf(file_bytes):

    document = None
    try:
        document = pymupdf.open(
            stream=file_bytes,
            filetype="pdf"
        )

        if document.needs_pass:
            raise ValueError(
                "This PDF is password protected."
            )

        extracted_pages = []

        for page_number, page in enumerate(
            document,
            start=1
        ):
            text = page.get_text("text")

            extracted_pages.append({
                "page_number": page_number,
                "text": text.strip()
            })

        document.close()

        return extracted_pages

    except Exception as error:
        raise ValueError(
            f"PDF extraction error: {error}"
        )
    finally:
        if document is not None:
            document.close()


# ==========================================
# 2. TXT FILE EXTRACTION
# ==========================================

def extract_txt(file_bytes):

    encodings = [
        "utf-8-sig",
        "utf-8",
        "cp1252",
        "latin-1"
    ]

    for encoding in encodings:
        try:
            text = file_bytes.decode(encoding)
            return text.strip()

        except UnicodeDecodeError:
            continue

    raise ValueError(
        "Unable to read TXT file."
    )


# ==========================================
# 3. COMMON DOCUMENT EXTRACTION FUNCTION
# ==========================================

def extract_document(file_name, file_bytes):

    file_name_lower = file_name.lower()

    if file_name_lower.endswith(".pdf"):

        pages = extract_pdf(file_bytes)

        full_text = "\n\n".join(
            page["text"]
            for page in pages
            if page["text"]
        )

        return {
            "filename": file_name,
            "file_type": "PDF",
            "pages": pages,
            "text": full_text
        }

    elif file_name_lower.endswith(".txt"):

        text = extract_txt(file_bytes)

        return {
            "filename": file_name,
            "file_type": "TXT",
            "pages": [],
            "text": text
        }

    else:
        raise ValueError(
            "Unsupported file type. Upload PDF or TXT."
        )
