import PyPDF2
from text_script import FrequencySummarizer


def get_pdf(file_path):
    """Extract text from a PDF file and summarize it."""
    text = ""
    with open(file_path, "rb") as pdf_file:
        reader = PyPDF2.PdfReader(pdf_file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "

    if not text.strip():
        with open("result.txt", "w+") as f:
            f.write("Could not extract text from the PDF file.")
        return

    fs = FrequencySummarizer()
    with open("result.txt", "w+") as f:
        from nltk.tokenize import sent_tokenize
        sentences = sent_tokenize(text)
        n = min(4, len(sentences))
        if n == 0:
            f.write("No summarizable content found in the PDF.")
            return
        for s in fs.summarize(text, n):
            f.write("*" + s)
