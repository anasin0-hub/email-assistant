import os

import chromadb
import ollama

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def build_prompt(email_text, context, style_examples):
    # Creates the prompt: examples of my past emails + background context + the email to answer.
    prompt = f"""Below are examples of my past emails. Use them ONLY to match my tone and phrasing. Do not respond to them or reuse their content.:

<style_examples>
{style_examples}
</style_examples> 

Background info that may be relevant (use only if it directly applies):
<background>
{context}
</background>

Write a reply to this email, and only this email. Do not invent attachments, names, or facts that are not in the email or the background info. Output only the reply text.End with a sign-off in the same style as my examples.:
<incoming_email>
{email_text}
</incoming_email>"""
    return prompt


def load_documents(folder_path):
    # Reads every .txt file in a folder (relative to this script) and returns a list of strings.
    full_path = os.path.join(BASE_DIR, folder_path)

    text_content = []
    try:
        for item in os.listdir(full_path):
            filepath = os.path.join(full_path, item)
            if item.endswith(".txt") and os.path.isfile(filepath):
                with open(filepath, "r", encoding="utf-8") as f:
                    text_content.append(f.read())
    except FileNotFoundError:
        print(f"Warning: folder not found: {full_path}")
        return []
    return text_content


def chunk_text(text, chunk_size=500, overlap=100):
    # Splits text into overlapping pieces so the search can match smaller, focused passages.
    # Overlap means a sentence cut at the edge of one chunk still appears whole in the next.
    chunks = []
    step = chunk_size - overlap
    for i in range(0, len(text), step):
        chunk = text[i:i + chunk_size].strip()
        if chunk:
            chunks.append(chunk)
    return chunks


def build_collection(chunks):
    # Builds the vector database ONCE, so we don't re-add everything for every email.
    client = chromadb.Client()
    collection = client.get_or_create_collection(name="context")
    if chunks:
        collection.add(
            documents=chunks,
            ids=[f"chunk{i}" for i in range(len(chunks))],
        )
    return collection


def retrieve_context(query, collection):
    # Finds the chunks most similar to the incoming email.
    if collection.count() == 0:
        return "No relevant context found."
    results = collection.query(
        query_texts=[query],
        n_results=min(1, collection.count()),  # how many chunks to return
    )
    docs = results["documents"][0]
    return "\n---\n".join(docs) if docs else "No relevant context found."


def generate_reply(prompt):
    # Sends the prompt to the local model and returns its reply.
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"]


def main():
    # Read the WHOLE style file (the old loop only kept the last line).
    style_path = os.path.join(BASE_DIR, "my_style_examples.txt")
    with open(style_path, "r", encoding="utf-8") as f:
        style_examples = f.read()

    documents = load_documents("my_docs")
    emails = load_documents("sample_emails")

    if not emails:
        print("No emails found in sample_emails/. Add some .txt files and try again.")
        return

    # Chunk all context docs, then build the database once.
    chunks = []
    for doc in documents:
        chunks.extend(chunk_text(doc))
    collection = build_collection(chunks)

    for email in emails:
        context = retrieve_context(email, collection)
        prompt = build_prompt(email, context, style_examples)
        reply = generate_reply(prompt)
        print("INCOMING:", email)
        print("DRAFT REPLY:", reply)
        print("---")

if __name__ == "__main__":
    main()
    