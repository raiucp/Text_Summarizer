"""URL summarization module - fetches a webpage and returns a summary."""
from lxml import html
import requests
from readability import Document
from summarizer import FrequencySummarizer

# Reuse a single summarizer instance across requests
_fs = FrequencySummarizer()


def get_url(url_var):
    """Fetch URL content and summarize it. Returns summary string."""
    response = requests.get(url_var, timeout=10)
    tree = html.fromstring(response.content)
    doc = Document(response.text)

    tree_text = tree.xpath(
        '//p/text() | //p/a/text() | //p/b/text() | //div/text() '
        '| //h2/text() | //h1/text() | //h2/a/text() '
        '| //h3/text() | //h3/a/text()'
    )

    # Build text in memory instead of writing intermediate files
    raw_parts = []
    for x in tree_text:
        encoded = str(x.encode("utf-8"))
        raw_parts.append(encoded)
    raw_text = "".join(raw_parts)

    # Clean up encoding artifacts in memory
    for pattern in ['"b"', "'b'", "'b", "b'"]:
        raw_text = raw_text.replace(pattern, "")

    # Summarize directly from string
    title = doc.title()
    sentences = _fs.summarize(raw_text, 4)
    result = title + '\n' + ''.join('*' + s for s in sentences)

    # Write result file (needed by app.py)
    with open('result.txt', 'w', encoding='utf-8') as f:
        f.write(result)

    return result