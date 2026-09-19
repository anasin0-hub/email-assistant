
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


def main():
    pass

if __name__ == "__main__":
    main()
