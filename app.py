import streamlit as st
import streamlit.components.v1 as components
import json
from deep_translator import MyMemoryTranslator
import time

st.set_page_config(
    page_title="Translator",
    page_icon= "📖",
    layout="centered"
)

if "history" not in st.session_state:
    st.session_state.history=[]

# heading
st.title("Language English & Hindi Translator👌")

# language selection
language = st.selectbox("Select Language", ["English-Hindi", "Hindi-English"])

# Input Text
text=st.text_area(
    "Enter your Text",
    placeholder="Enter Your Sentence---"
)

# Translate Button
if st.button("Translate Your Text", use_container_width=True):
    if text.strip():
        try:
            with st.spinner("Converting....."):
                if language=="English-Hindi":
                    translated = MyMemoryTranslator(
                        source="english",
                        target="hindi"
                    ).translate(text)
                else:
                    translated = MyMemoryTranslator(
                                            source="hindi",
                                            target="english"
                                        ).translate(text)

            st.session_state.translated = translated

            #add history
            st.session_state.history.append({
                "Input":text,
                "Language":language,
                "Translation":translated
            })

            st.success("Converting text sucessfull....")
            time.sleep(1)
        except Exception as e:
            st.error("Converting Text Falid Please Try Again")
            st.caption(str(e))
    else:
        st.warning("Please Enter Some Text")


#Display Translation

if "translated" in st.session_state:
    translated = st.session_state.translated
    st.subheader("😊Convert Text :")
    st.text_area("Your Text Convert : ",
                 value=translated,
                 height=120,
                 key="translated_output")

    # copy translation button
    translated_json = json.dumps(translated)

    components.html(
        f"""
        <button onclick='copyText()'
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
            }} catch (error) {{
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
        reversed(st.session_state.history), start=1
    ):
        st.markdown(f"### Translation {i}")

        st.write("*Input:*", item["Input"])
        st.write("*Language:*", item["Language"])
        st.write("*Translation:*", item["Translation"])

        st.divider()

    # Clear History Button
    if st.button("🗑️ Clear History"):

        st.session_state.history = []

        st.rerun()

else:
    st.info("No translation history available yet.")