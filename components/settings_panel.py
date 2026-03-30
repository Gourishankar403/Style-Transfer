import streamlit as st

def render_settings():
    st.subheader("Step 3 — Settings")
    with st.expander("⚙️ Advanced options"):
        num_steps = st.slider(
            "Optimization steps",
            min_value=50, max_value=500, value=300, step=50,
            help="More steps = more stylized, but slower"
        )
        style_weight = st.select_slider(
            "Style strength",
            options=[10_000, 100_000, 500_000, 1_000_000, 5_000_000],
            value=1_000_000,
            format_func=lambda x: f"{x:,}",
            help="Higher = painting style dominates more"
        )
    return num_steps, style_weight