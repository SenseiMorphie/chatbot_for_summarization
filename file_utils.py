import PyPDF2

def read_file(uploaded_file):
    if uploaded_file.name.endswith(".txt") or uploaded_file.name.endswith(".md"):
        return uploaded_file.read().decode("utf-8")

    elif uploaded_file.name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return text

    else:
        return ""