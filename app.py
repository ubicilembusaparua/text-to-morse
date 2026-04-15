"""Streamlit UI for bidirectional text and Morse conversion."""

from __future__ import annotations

import streamlit as st

from morse_converter import SUPPORTED_CHARACTERS, morse_to_text, text_to_morse

st.set_page_config(
    page_title="Morse Studio",
    page_icon="⚡",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at top left, rgba(99, 102, 241, 0.24), transparent 30%),
                radial-gradient(circle at top right, rgba(14, 165, 233, 0.18), transparent 24%),
                linear-gradient(180deg, #081120 0%, #0b1726 52%, #06101b 100%);
            color: #ecf2ff;
        }
        .hero {
            padding: 2.25rem 2.1rem 1.75rem;
            border: 1px solid rgba(148, 163, 184, 0.18);
            border-radius: 24px;
            background: rgba(8, 15, 28, 0.76);
            box-shadow: 0 20px 60px rgba(2, 8, 23, 0.45);
            backdrop-filter: blur(16px);
            margin-bottom: 1.25rem;
        }
        .hero h1 {
            margin: 0;
            font-size: 3rem;
            line-height: 1.05;
            color: #f8fbff;
        }
        .hero p {
            margin: 0.8rem 0 0;
            color: rgba(226, 232, 240, 0.82);
            max-width: 62ch;
            font-size: 1.02rem;
        }
        .pill-row {
            display: flex;
            flex-wrap: wrap;
            gap: 0.6rem;
            margin-top: 1.2rem;
        }
        .pill {
            display: inline-flex;
            align-items: center;
            gap: 0.45rem;
            padding: 0.46rem 0.72rem;
            border-radius: 999px;
            background: rgba(30, 41, 59, 0.85);
            border: 1px solid rgba(148, 163, 184, 0.18);
            color: #dbeafe;
            font-size: 0.88rem;
        }
        section[data-testid="stSidebar"] {
            background: rgba(4, 10, 19, 0.84);
        }
        .converter-card {
            padding: 1.2rem;
            border: 1px solid rgba(148, 163, 184, 0.16);
            border-radius: 22px;
            background: rgba(15, 23, 42, 0.72);
            box-shadow: 0 18px 50px rgba(2, 8, 23, 0.34);
            backdrop-filter: blur(12px);
        }
        .output-card {
            padding: 1rem 1.1rem;
            border-radius: 18px;
            border: 1px solid rgba(96, 165, 250, 0.24);
            background: rgba(3, 12, 25, 0.75);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <h1>Morse Studio</h1>
        <p>
            A polished bidirectional converter for turning text into Morse code or decoding
            Morse back into readable text, with clean handling for unsupported symbols.
        </p>
        <div class="pill-row">
            <span class="pill">Text to Morse</span>
            <span class="pill">Morse to Text</span>
            <span class="pill">Streamlit-ready</span>
            <span class="pill">Deployable</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.sidebar.header("Converter Mode")
mode = st.sidebar.radio(
    "Choose direction",
    ("Text to Morse", "Morse to Text"),
    label_visibility="collapsed",
)

st.sidebar.markdown(
    """
    **Reference**

    - Letters separate with one space
    - Words separate with ` / `
    - Unsupported tokens are reported and skipped
    """
)

st.markdown("<div class='converter-card'>", unsafe_allow_html=True)

left, right = st.columns([1.3, 0.9], gap="large")

with left:
    prompt_label = "Enter text" if mode == "Text to Morse" else "Enter Morse code"
    prompt_help = (
        "Type regular text. Example: Hello, World!"
        if mode == "Text to Morse"
        else "Use spaces between letters and / between words. Example: .... . .-.. .-.. --- / .-- --- .-. .-.. -.."
    )
    input_text = st.text_area(
        prompt_label,
        placeholder=prompt_help,
        height=180,
    )

    convert_clicked = st.button(f"Convert {mode}", use_container_width=True)

with right:
    with st.expander("Supported Morse characters", expanded=True):
        st.write(SUPPORTED_CHARACTERS)
    with st.expander("Format notes", expanded=False):
        st.write("Word separators are ` / ` in both directions.")
        st.write("Unsupported characters and tokens appear in a warning after conversion.")

if convert_clicked:
    if not input_text.strip():
        st.info("Please enter some content to convert.")
    else:
        if mode == "Text to Morse":
            converted_text, unsupported_items = text_to_morse(input_text)
            output_title = "Morse Output"
            output_placeholder = "(no supported characters found)"
            warning_prefix = "Unsupported characters were skipped: "
        else:
            converted_text, unsupported_items = morse_to_text(input_text)
            output_title = "Text Output"
            output_placeholder = "(no valid Morse tokens found)"
            warning_prefix = "Unsupported Morse tokens were skipped: "

        st.markdown("<div class='output-card'>", unsafe_allow_html=True)
        st.subheader(output_title)
        st.code(converted_text or output_placeholder, language="text")
        st.download_button(
            "Download output",
            data=converted_text or "",
            file_name="morse_output.txt",
            mime="text/plain",
            use_container_width=True,
        )
        st.markdown("</div>", unsafe_allow_html=True)

        if unsupported_items:
            formatted_items = ", ".join(repr(item) for item in unsupported_items)
            st.warning(f"{warning_prefix}{formatted_items}")

st.markdown("</div>", unsafe_allow_html=True)
