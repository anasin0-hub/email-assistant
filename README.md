# Email Assistant

Email Assistant creates draft replies to sample emails using a local Ollama language model. It uses your writing examples to match your tone and retrieves relevant background information from your own documents.

## Features

- Drafts replies with the local `llama3.2:3b` model; emails are not sent.
- Uses `my_style_examples.txt` to guide the tone and sign-off.
- Searches text documents in `my_docs/` for relevant background context.
- Reads `.txt` email examples from `sample_emails/` and prints each email with its draft reply.

## Requirements

- Python 3
- [Ollama](https://ollama.com/) installed and running locally
- The `llama3.2:3b` model downloaded in Ollama

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/anasin0-hub/email-assistant.git
cd email-assistant
```

Create and activate a virtual environment, then install the Python dependencies:

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install dependencies and download the model:

```bash
python -m pip install -r requirements.txt
ollama pull llama3.2:3b
```

## Usage

Make sure Ollama is running. Add your own writing examples to `my_style_examples.txt`, background `.txt` files to `my_docs/`, and email `.txt` files to `sample_emails/`. Then run:

```bash
python project.py
```

The program prints each incoming email and its draft reply in the terminal. Review drafts before using them.

## License

No license file is currently included in this repository.
