import os
import re
from cryptography.fernet import Fernet


def get_key():
    """Checks for key.key in the current folder; loads it or generates a new one."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    key_path = os.path.join(script_dir, "key.key")

    if os.path.exists(key_path):
        with open(key_path, "rb") as key_file:
            return key_file.read()
    else:
        key = Fernet.generate_key()
        with open(key_path, "wb") as key_file:
            key_file.write(key)
        return key


def encrypt_text(text, key):
    """Encrypts a plain text string using the provided Fernet key."""
    fernet = Fernet(key)
    encoded_text = text.encode("utf-8")
    return fernet.encrypt(encoded_text)


def decrypt_text(encrypted_data, key):
    """Decrypts encrypted bytes back into a plain text string."""
    fernet = Fernet(key)
    decrypted_bytes = fernet.decrypt(encrypted_data)
    return decrypted_bytes.decode("utf-8")


def chunk_document(text, chunk_size=500):
    """Splits a document into chunks of roughly chunk_size without cutting mid-sentence."""
    # Split by sentence endings (. ! ?) followed by whitespace, or by newlines
    sentences = re.split(r"(?<=[.!?])\s+|\n+", text.strip())

    chunks = []
    current_chunk = ""

    for sentence in sentences:
        if not sentence:
            continue

        # If adding the next sentence stays within the limit, append it
        if len(current_chunk) + len(sentence) + 1 <= chunk_size:
            current_chunk = f"{current_chunk} {sentence}".strip()
        else:
            # Save the current chunk if it's not empty
            if current_chunk:
                chunks.append(current_chunk)

            # Handle edge case where a single sentence is longer than chunk_size
            if len(sentence) > chunk_size:
                for i in range(0, len(sentence), chunk_size):
                    chunks.append(sentence[i : i + chunk_size])
                current_chunk = ""
            else:
                current_chunk = sentence

    if current_chunk:
        chunks.append(current_chunk)

    return chunks


def search_chunks(question, chunks):
    """Scores chunks based on keyword overlap with the question and returns the best match."""
    stop_words = {
        "what",
        "is",
        "the",
        "how",
        "a",
        "an",
        "in",
        "on",
        "at",
        "to",
        "for",
        "of",
        "and",
        "or",
        "are",
        "was",
        "were",
        "do",
        "does",
        "did",
        "why",
        "when",
        "where",
        "who",
        "which",
        "can",
        "could",
        "would",
        "should",
    }

    # Extract alphanumeric words, lowercase them, and filter out stop words
    words = re.findall(r"\b\w+\b", question.lower())
    keywords = [word for word in words if word not in stop_words]

    if not keywords:
        return None

    best_chunk = None
    highest_score = 0

    for chunk in chunks:
        chunk_words = set(re.findall(r"\b\w+\b", chunk.lower()))
        # Count how many unique question keywords appear in this chunk
        score = sum(1 for kw in keywords if kw in chunk_words)

        if score > highest_score:
            highest_score = score
            best_chunk = chunk

    return best_chunk


def ask_question(question, encrypted_file, key):
    """Decrypts the file, splits it into chunks, and searches for the best answer."""
    if not os.path.exists(encrypted_file):
        return "Error: Encrypted file not found."

    with open(encrypted_file, "rb") as file:
        encrypted_data = file.read()

    plain_text = decrypt_text(encrypted_data, key)
    chunks = chunk_document(plain_text)
    best_match = search_chunks(question, chunks)

    if best_match:
        return best_match
    return "No answer found in this document"


# Example usage (runs only when executed directly)
if __name__ == "__main__":
    # 1. Get or create encryption key
    secret_key = get_key()

    # 2. Sample confidential text
    sample_doc = (
        "Project Apollo is scheduled to launch on October 15th. "
        "The primary server is located in the Zurich vault. "
        "Emergency override codes are stored offline with the security director."
    )

    # 3. Encrypt and save to a local file
    enc_file_path = "secret_notes.enc"
    with open(enc_file_path, "wb") as f:
        f.write(encrypt_text(sample_doc, secret_key))

    # 4. Ask a question
    query = "Where is the primary server located?"
    print(f"Q: {query}")
    print(f"A: {ask_question(query, enc_file_path, secret_key)}")
