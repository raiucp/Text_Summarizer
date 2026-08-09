"""Text file summarization module."""
from summarizer import FrequencySummarizer

# Reuse a single summarizer instance across requests
_fs = FrequencySummarizer()


def get_text(file_name):
    """Summarize a text file. Returns summary string."""
    with open(file_name, "r", encoding='utf-8') as file:
        text = file.read()

    sentences = _fs.summarize(text, 4)
    result = ''.join('*' + s for s in sentences)

    # Write result file (needed by app.py)
    with open('result.txt', 'w', encoding='utf-8') as f:
        f.write(result)

    return result