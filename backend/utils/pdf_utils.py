from pypdf import PdfReader

def extract_text_from_pdf(file):
    """
    Extract raw text from uploaded PDF.
    """
    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text.strip()
