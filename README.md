# Language Translation Tool 🌍

## About the Project
The Language Translation Tool is a Python-based application that translates text from one language to another using the DeepL Translation API. It provides a simple and user-friendly interface built with Streamlit.

## Features
- Translate text between supported languages.
- Select source and target languages.
- Simple and interactive Streamlit interface.
- Real-time translation using the DeepL API.
- Secure API key management using environment variables.

## Technologies Used
- Python
- Streamlit
- DeepL API
- python-dotenv

## Project Structure
```text
CodeAlpha_LanguageTranslationTool/
├── app.py
├── translator.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:
   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Navigate to the project folder.

3. Install dependencies:
   `pip install -r requirements.txt`

4. Create a `.env` file and add your DeepL API key:
   `DEEPL_AUTH_KEY=302f220b-c74d-4aea-b840-b548c79d011b:fx

5. Run the application:
   `streamlit run app.py`

## Usage
1. Enter the text you want to translate.
2. Select the source language.
3. Select the target language.
4. Click the Translate button.
5. View the translated output.

## Author
Neha Jagdish Zanje

## Internship
CodeAlpha Virtual Internship