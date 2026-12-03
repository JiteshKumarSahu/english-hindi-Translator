
import streamlit as st
import streamlit.components.v1 as components
import json
import time
from deep_translator import MyMemoryTranslator

# Page Configuration
st.set_page_config(
    page_title="Translator",
    page_icon="📖",
    layout="centered"
)

# Initialize Session State
if "history" not in st.session_state:
    st.session_state.history = []

if "translated" not in st.session_state:
    st.session_state.translated = ""

# Heading
st.title("Language English & Hindi Translator 👌")

st.write("Translate your text between English and Hindi.")

# Language Selection
language = st.selectbox(
    "Select Language",
    ["English-Hindi", "Hindi-English"]
)

# Input Text
text = st.text_area(
    "Enter your Text",
    placeholder="Enter Your Sentence..."
)

# Translation Function with Retry
@st.cache_data(ttl=3600)
def translate_text(text, source, target):

    for attempt in range(3):

        try:
            translator = MyMemoryTranslator(
                source=source,
                target=target
            )

            result = translator.translate(text)

            if result:
                return result

        except Exception as e:

            if attempt == 2:
                raise e

            # Wait before retrying
            time.sleep(2 ** (attempt + 1))

    return None


# Translate Button
if st.button("Translate Your Text", use_container_width=True):

    if text.strip():

        try:

            with st.spinner("Converting..."):

                if language == "English-Hindi":

                    translated = translate_text(
                        text.strip(),
                        "english",
                        "hindi"
                    )

                else:

                    translated = translate_text(
                        text.strip(),
                        "hindi",
                        "english"
                    )

            if translated:

                st.session_state.translated = translated

                # Add History
                st.session_state.history.append({
                    "Input": text,
                    "Language": language,
                    "Translation": translated
                })

                st.success("Translation successful!")

            else:
                st.error("Translation failed. Please try again.")

        except Exception as e:

            st.error("Translation server is busy. Please try again later.")
            st.caption(str(e))

    else:
        st.warning("Please enter some text.")


# Display Translation
if st.session_state.translated:

    translated = st.session_state.translated

    st.subheader("😊 Converted Text")

    st.text_area(
        "Your Translated Text:",
        value=translated,
        height=120,
        key="translated_output"
    )

    # Copy Translation Button
    translated_json = json.dumps(translated)

    components.html(
        f"""
        <button onclick="copyText()"
        style="
            background-color:#2563eb;
            color:white;
            padding:10px 20px;
            border:none;
            border-radius:8px;
            cursor:pointer;
            font-size:15px;
        ">
            📋 Copy Translation
        </button>

        <script>
        const text = {translated_json};

        async function copyText() {{
            try {{
                await navigator.clipboard.writeText(text);
                alert("Copied Successfully!");
            }}
            catch(error) {{
                alert("Copy failed. Please copy manually.");
            }}
        }}
        </script>
        """,
        height=50
    )


# Translation History
st.divider()

st.header("📚 Translation History")

if st.session_state.history:

    for i, item in enumerate(
        reversed(st.session_state.history),
        start=1
    ):

        st.markdown(f"### Translation {i}")

        st.write("**Input:**", item["Input"])

        st.write("**Language:**", item["Language"])

        st.write("**Translation:**", item["Translation"])

        st.divider()

    # Clear History
    if st.button("🗑️ Clear History"):

        st.session_state.history = []

        st.session_state.translated = ""

        st.rerun()

else:

    st.info("No translation history available yet.")
