from pathlib import Path
import streamlit.components.v1 as components

html = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
components.html(html, height=850, scrolling=True)
