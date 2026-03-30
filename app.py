import streamlit as st
from components.header import render_header
from components.image_uploader import render_uploader
from components.style_selector import render_style_selector
from components.settings_panel import render_settings
from components.result_viewer import render_result
from core.transfer import run_style_transfer
import os

st.set_page_config(page_title="Neural Style Transfer", page_icon="🎨", layout="wide")

STYLES = {
    "Starry Night":{"file": "styles/starry_night.jpg",  "emoji": "🌌"},
    "The Scream":   {"file": "styles/the_scream.jpg",    "emoji": "😱"},
    "Kandinsky":    {"file": "styles/kandinsky.jpg",     "emoji": "🔶"},
    "Great Wave":   {"file": "styles/great_wave.jpg",    "emoji": "🌊"},
    "Mosaic":{"file": "styles/mosaic.jpg",        "emoji": "🟦"},
}

render_header()
st.divider()

left, right = st.columns([1, 1], gap="large")

with left:
    content_img = render_uploader()
    st.divider()
    selected_style = render_style_selector(STYLES)
    st.divider()
    num_steps, style_weight = render_settings()
    st.divider()
    run = st.button("✨ Stylize my photo", use_container_width=True, type="primary")

with right:
    render_result()

if run:
    if content_img is None:
        st.error("Please upload a photo first!")
    else:
        style_path=STYLES[selected_style]["file"]
        if not os.path.exists(style_path):
            st.error(f"Style image missing: `{style_path}` — run `python setup.py` first.")
        else:
            with right:
                bar = st.progress(0, text="Starting...")

                def on_progress(step,total):
                    bar.progress(int(step/total*100), text=f"Step {step} / {total}")

                result = run_style_transfer(
                    content_input=content_img,
                    style_input=style_path,
                    num_steps=num_steps,
                    style_weight=style_weight,
                    progress_callback=on_progress,
                )
                st.session_state["result_img"] = result
                bar.empty()
                st.rerun()