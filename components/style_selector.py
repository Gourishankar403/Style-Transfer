import streamlit as st

def render_style_selector(styles: dict) -> str:
    st.subheader("Step 2 — Pick a style")

    if "selected_style" not in st.session_state:
        st.session_state["selected_style"] = list(styles.keys())[0]

    names = list(styles.keys())
    cols = st.columns(len(names))

    for col, name in zip(cols, names):
        with col:
            meta = styles[name]
            is_selected = st.session_state["selected_style"] == name
            label = f"{meta['emoji']} **{name}**" if is_selected else f"{meta['emoji']} {name}"
            if st.button(label, key=f"style_{name}", use_container_width=True):
                st.session_state["selected_style"] = name
                st.rerun()

    st.info(f"Selected: **{st.session_state['selected_style']}**")
    return st.session_state["selected_style"]