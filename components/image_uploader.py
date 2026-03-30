import streamlit as st
from PIL import Image

def render_uploader():
    st.subheader("Step 1 — Upload your photo")
    uploaded = st.file_uploader("Choose a JPG or PNG", type=["jpg", "jpeg", "png"])
    if uploaded:
        img = Image.open(uploaded).convert("RGB")
        st.image(img, use_container_width=True)
        return img
    return None