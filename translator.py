import os
import deepl
from dotenv import load_dotenv

load_dotenv()

auth_key = os.getenv("DEEPL_AUTH_KEY")

if not auth_key:
    raise ValueError("DeepL API key not found. Check your .env file.")

client = deepl.DeepLClient(auth_key)


def translate_text(text, source_language, target_language):

    if not text or not text.strip():
        raise ValueError("Please enter some text to translate.")

    result = client.translate_text(
        text,
        source_lang=source_language.upper(),
        target_lang=target_language.upper()
    )

    return result.text