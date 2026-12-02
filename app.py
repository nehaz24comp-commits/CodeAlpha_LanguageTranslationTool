from translator import translate_text
import streamlit as st

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.markdown("""
<style>
.stSelectbox label,
.stTextArea label {
    color: #FFFFFF !important;
    font-weight: 600 !important;
}            
.stApp {
    background: linear-gradient(135deg, #101426, #25204a);
    color: #ffffff;
}

.main .block-container {
    max-width: 850px;
    padding-top: 3rem;
}

.hero {
    text-align: center;
    padding: 25px 10px;
}

.hero h1 {
    font-size: 42px;
    color: #ffffff;
    font-weight: 800;
}

.hero p {
    color: #c4c3dc;
    font-size: 17px;
}

.panel {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(255, 255, 255, 0.15);
    border-radius: 18px;
    padding: 22px;
    margin-top: 15px;
}

.stTextArea textarea {
    background-color: #f4f2ff;
    color: #25203f;
    border-radius: 12px;
}

.stButton button {
    background: linear-gradient(90deg, #7856e8, #a05af0);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: 700;
    width: 100%;
    transition: 0.3s;
}

.stButton button:hover {
    background: linear-gradient(90deg, #6540d0, #8d42df);
    color: white;
    transform: translateY(-2px);
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🌍 Language Translator</h1>
    <p>Break language barriers. Connect with the world.</p>
</div>
""", unsafe_allow_html=True)

languages = {
    "English": "EN",
    "Hindi": "HI",
    "Marathi": "MR",
    "French": "FR",
    "German": "DE",
    "Spanish": "ES"
}

st.markdown('<div class="panel">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Translate from",
        list(languages.keys())
    )

with col2:
    target_language = st.selectbox(
        "Translate to",
        list(languages.keys()),
        index=1
    )

text = st.text_area(
    "Enter your text",
    placeholder="Type or paste your text here...",
    height=160
)

translate_button = st.button("✨ Translate Now")

st.markdown('</div>', unsafe_allow_html=True)

if translate_button:
    if not text.strip():
        st.warning("Please enter some text first.")

    elif source_language == target_language:
        st.warning("Please select two different languages.")

    else:
        try:
            translated_text = translate_text(
                text,
                languages[source_language],
                languages[target_language]
            )

            st.subheader("✨ Translated Text")
            st.text_area(
                "Your translation:",
                value=translated_text,
                height=160
            )

        except Exception as e:
            st.error(f"Translation failed: {e}")
