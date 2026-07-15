
from utils.back_translation import back_translate
import streamlit as st
from utils.llm import generate_response
from utils.prompts import build_prompt
from utils.similarity import calculate_similarity
st.set_page_config(
    page_title="ToneShift",
    page_icon="✍️",
    layout="wide"
)
def load_css(file_name):
    with open(file_name) as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css("styles/style.css")

st.markdown("""
<style>

.block-container{
    padding-top:2rem;
}

.stButton>button{
    border-radius:12px;
    height:55px;
    font-size:18px;
    font-weight:bold;
}

.stDownloadButton>button{
    border-radius:10px;
}

</style>
""",unsafe_allow_html=True)




st.markdown("---")

# st.markdown(
#     """
#     <h1 style='text-align:center; color:#4F8BF9;'>
#         ✍️ ToneShift
#     </h1>

#     <h4 style='text-align:center; color:gray;'>
#         Audience-Aware AI Rewriter using Google Gemini
#     </h4>

#     """,
#     unsafe_allow_html=True
# )

# st.markdown("---")
st.markdown(
    """
    <div class="title-box">
        <h1>✍️ ToneShift</h1>
        <p>Audience-Aware AI Rewriter using Google Gemini</p>
    </div>
    """,
    unsafe_allow_html=True
)

with st.expander("⚙️ Rewrite Settings", expanded=True):

    st.markdown("### ✍️ Enter your text")

    text = st.text_area(
    "",
    height=220,
    label_visibility="collapsed"
)
    

    tone = st.selectbox(
        "Choose Tone",
        [
            "Formal",
            "Casual",
            "Professional",
            "Friendly",
            "Child-Friendly",
            "Executive Summary"
        ]
    )

    audience = st.selectbox(
        "Target Audience",
        [
            "General",
            "Students",
            "Kids",
            "Teachers",
            "Executives"
        ]
    )

    length = st.select_slider(
        "Length",
        options=["Short","Medium","Long"],
        value="Medium"
    )

    formality = st.slider(
        "Formality",
        1,
        10,
        5
    )

if st.button(
    "🚀 Rewrite",
    use_container_width=True):
        if not text.strip():
            st.warning("⚠ Please enter some text before clicking Rewrite.")
            st.stop()

        st.caption(
        f"Tone: **{tone}** | Audience: **{audience}** | Length: **{length}** | Formality: **{formality}/10**"
    )

        prompt = build_prompt(
        text=text,
        tone=tone,
        audience=audience,
        length=length,
        formality=formality
    )

        with st.spinner("🔄 Rewriting your text... Please wait..."):

                response = generate_response(prompt)

                if response.startswith("⚠️"):
                    st.error(response)
                    st.stop()

        back_translation = back_translate(response)

        if back_translation.startswith("⚠️"):
                st.error(back_translation)
                st.stop()

        similarity = calculate_similarity(
                text,
                back_translation
            )

        col1, col2 = st.columns(2)

        # with col1:
        #     st.subheader("📄 Original Text")
        #     st.write(text)

        # with col2:
        #     st.markdown("## ✨ Rewritten Text")
        #     st.write(response)
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### 📄 Original Text")

            st.markdown(
                f"""
                <div class="output-card">
                    {text}
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:
            st.markdown("### ✨ Rewritten Text")

            st.markdown(
                f"""
                <div class="output-card">
                    {response}
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("<br>", unsafe_allow_html=True)

        download_report = f"""
        ==========================================
                    ToneShift Report
        ==========================================

        Rewrite Settings
        ----------------
        Tone        : {tone}
        Audience    : {audience}
        Length      : {length}
        Formality   : {formality}/10

        ==========================================

        📄 ORIGINAL TEXT
        ------------------------------------------

        {text}

        ==========================================

        ✨ REWRITTEN TEXT
        ------------------------------------------

        {response}

        ==========================================

        🔄 BACK TRANSLATION
        ------------------------------------------

        {back_translation}

        ==========================================

        📊 MEANING PRESERVATION SCORE
        ------------------------------------------

        Similarity : {similarity:.2f}%

        ==========================================
        Generated using ToneShift AI
        ==========================================
        """

        st.download_button(
            label="📥 Download Full Report",
            data=download_report,
            file_name="ToneShift_Report.txt",
            mime="text/plain",
            use_container_width=True
        )

        # with btn2:
        #     st.button(
        #         "📋 Copy",
        #         disabled=True,
        #         use_container_width=True
        #     )
        st.divider()
        st.markdown("## 🔄 Back Translation")

        st.markdown(
        f"""
        <div class="result-card">
        {back_translation}
        </div>
        """,
        unsafe_allow_html=True
)
        st.divider()

        st.subheader("Meaning Preservation Score")

        st.metric(
            label="Similarity",
            value=f"{similarity:.2f}%"
        )
        # st.progress(min(float(similarity) / 100, 1.0))
        progress = float(similarity) / 100

        st.progress(progress)

        st.write(f"Semantic Similarity: **{similarity:.2f}%**")

        if similarity >= 85:
                st.success(
            f"✅ Meaning preserved with {similarity:.2f}% semantic similarity."
        )
        elif similarity >= 70:
                st.warning("⚠️ Minor meaning changes detected.")
        else:
                st.error("❌ Significant meaning drift detected.")
        st.divider()

        st.caption(
            "Built with ❤️ using Python, Streamlit, Google Gemini API and Sentence Transformers."
        )








