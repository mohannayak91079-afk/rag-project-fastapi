
import PyPDF2
import docx

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            return " ".join([p.extract_text() or "" for p in reader.pages])
    elif file_path.endswith(".docx"):
        doc = docx.Document(file_path)
        return " ".join([p.text for p in doc.paragraphs])
    else:
        with open(file_path, "r", errors="ignore") as f:
            return f.read()

def clean_text(text):
    return text.replace("\n", " ").strip()

def chunk_text(text, chunk_size=300):
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]
