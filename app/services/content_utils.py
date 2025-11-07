from bs4 import BeautifulSoup
import re

def remove_tags(html_content):
    soup = BeautifulSoup(html_content, "lxml")
    return soup.get_text(separator=' ', strip=True)


def chunk_text(text, max_chunk_size=500, overlap=100):
    # Split text into sentences (simple rule-based split)
    sentences = re.split(r'(?<=[.!?]) +', text)

    chunks = []
    current_chunk = []
    current_length = 0

    for sentence in sentences:
        sentence_length = len(sentence)

        # If adding this sentence exceeds the max chunk size, finalize current chunk
        if current_length + sentence_length > max_chunk_size and current_chunk:
            chunked_text = ' '.join(current_chunk).strip()
            chunks.append(chunked_text)

            # Start new chunk with overlap
            if overlap > 0:
                overlap_text = chunked_text[-overlap:]
                current_chunk = [overlap_text, sentence]
                current_length = len(overlap_text) + sentence_length
            else:
                current_chunk = [sentence]
                current_length = sentence_length
        else:
            # Keep adding sentences
            current_chunk.append(sentence)
            current_length += sentence_length

    # Add the last chunk
    if current_chunk:
        chunks.append(' '.join(current_chunk).strip())

    return chunks