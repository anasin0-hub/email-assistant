

def build_prompt(email_text, context, style_examples):

    """Combines an incoming email, retrieved context, and style examples into one prompt string."""
    prompt = f"""Here are examples of how I write emails:
    
{style_examples}

Here is some relevant background information:
{context}

Now write a reply in my voice to this email:

INCOMING:
{email_text}

MY REPLY:"""
    return prompt

def load_documents(folder_path):
    import os
    # Get the directory where project.py lives
    base_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(base_dir, folder_path)

    text_content = []
    try:
        contents = os.listdir(full_path)
        for item in contents:
            filepath = os.path.join(full_path, item)
            if item.endswith(".txt") and os.path.isfile(filepath):
                with open(filepath, "r", encoding="utf-8") as f:
                    text_content.append(f.read())
    except FileNotFoundError:
        return []
    return text_content
 
def main():
    pass

if __name__ == "__main__":
    main()
print(load_documents('my_docs')) 