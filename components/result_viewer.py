import streamlit as st
import io

def render_result():
    st.subheader("Result")

    if "result_img" not in st.session_state:
        st.info("Your stylized image will appear here once you hit Stylize.")
    else:
        st.image(st.session_state["result_img"], use_container_width=True)
        buf = io.BytesIO()
        st.session_state["result_img"].save(buf, format="PNG")
        st.download_button(
            label="⬇️ Download result",
            data=buf.getvalue(),
            file_name="stylized.png",
            mime="image/png",
            use_container_width=True,
        )
        if st.button("🔄 Reset", use_container_width=True):
            del st.session_state["result_img"]
            st.rerun()