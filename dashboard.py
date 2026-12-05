
import streamlit as st
import pandas as pd
import plotly.express as px

from src.autocorrect import correct_text, get_corrections
from src.autocomplete import predict_next_word
from src.text_analysis import analyze_text


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Typing Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #EAF3FF, #F2EEFF);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #173B75, #6046A5);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin-bottom: 5px;
}

.hero p {
    color: #E4E9FF;
    font-size: 15px;
}

.section-heading {
    color: #173B75;
    font-size: 25px;
    font-weight: 750;
}

div[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #DCE5F5;
    box-shadow: 0 3px 12px rgba(30, 60, 110, 0.06);
}

.stButton > button {
    background: linear-gradient(90deg, #315FCE, #7251B5);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover {
    color: white;
    border: none;
    opacity: 0.9;
}

[data-testid="stSidebar"] {
    background: #E4EDFC;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SESSION STATE
# ==========================================

if "correction_history" not in st.session_state:
    st.session_state.correction_history = []

if "selected_suggestion" not in st.session_state:
    st.session_state.selected_suggestion = ""


# ==========================================
# HERO HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <h1>🧠 Smart Typing Assistant</h1>
    <p>
        Intelligent Autocomplete | Autocorrect |
        Text Analytics
    </p>
    <p>
        Explore smarter typing through
        Natural Language Processing.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("🧠 Smart Typing")
st.sidebar.caption("NLP Intelligence Platform")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Executive Overview",
        "✍️ Autocorrect",
        "🔮 Autocomplete",
        "📊 Text Analytics",
        "📁 Correction History"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### ⚙️ Technology Stack")

st.sidebar.write("🐍 Python")
st.sidebar.write("📝 PySpellChecker")
st.sidebar.write("📊 Pandas")
st.sidebar.write("📈 Plotly")
st.sidebar.write("🌐 Streamlit")

st.sidebar.divider()

st.sidebar.caption(
    "Oasis Infobyte Internship | Task 2"
)


# ==========================================
# EXECUTIVE OVERVIEW
# ==========================================

if page == "🏠 Executive Overview":

    st.markdown(
        '<div class="section-heading">Executive Overview</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Welcome to your intelligent typing workspace."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Core Modules", "3")
    col2.metric("Prediction Models", "2")
    col3.metric(
        "Corrections Made",
        len(st.session_state.correction_history)
    )

    st.divider()

    st.subheader("🚀 Platform Capabilities")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("### ✍️ Intelligent Autocorrect")

        st.write(
            "Detect spelling mistakes and generate "
            "corrected text with correction history."
        )

        st.markdown("### 🔮 Contextual Autocomplete")

        st.write(
            "Generate ranked next-word suggestions "
            "using bigram and trigram models."
        )

    with c2:

        st.markdown("### 📊 Text Intelligence")

        st.write(
            "Analyze word counts, unique words, "
            "sentences and word frequencies."
        )

        st.markdown("### 📁 Correction Reports")

        st.write(
            "Review spelling corrections and export "
            "the correction history."
        )

    st.info(
        "Start by selecting a tool from the sidebar."
    )


# ==========================================
# AUTOCORRECT
# ==========================================

elif page == "✍️ Autocorrect":

    st.markdown(
        '<div class="section-heading">✍️ Spelling Correction</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Enter text below to identify and correct spelling mistakes."
    )

    user_text = st.text_area(
        "Enter your text",
        placeholder="Example: I am lerning pythn and machne lerning.",
        height=150,
        key="correct_input"
    )

    if st.button("✨ Correct My Text", key="correct_button"):

        if user_text.strip():

            corrected = correct_text(user_text)
            corrections = get_corrections(user_text)

            st.session_state.last_original = user_text
            st.session_state.last_corrected = corrected

            st.session_state.correction_history.append({
                "Original Text": user_text,
                "Corrected Text": corrected,
                "Corrections": len(corrections)
            })

            st.subheader("Correction Results")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Original Text**")
                st.info(user_text)

            with col2:
                st.markdown("**Corrected Text**")
                st.success(corrected)

            st.metric(
                "Spelling Corrections",
                len(corrections)
            )

            if corrections:

                correction_df = pd.DataFrame(corrections)

                st.markdown("### Correction Details")

                st.dataframe(
                    correction_df,
                    use_container_width=True,
                    hide_index=True
                )

                csv = correction_df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇️ Download Corrections CSV",
                    data=csv,
                    file_name="spelling_corrections.csv",
                    mime="text/csv"
                )

            else:
                st.success("Your text looks good!")

        else:
            st.warning("Please enter some text.")


# ==========================================
# AUTOCOMPLETE
# ==========================================

elif page == "🔮 Autocomplete":

    st.markdown(
        '<div class="section-heading">🔮 Next Word Prediction</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Enter a phrase to receive context-based word predictions."
    )

    user_text = st.text_input(
        "Start typing",
        placeholder="i love machine",
        key="prediction_input"
    )

    if st.button("🚀 Predict Next Word"):

        if user_text.strip():

            suggestions = predict_next_word(user_text)

            st.session_state.current_suggestions = suggestions

            if suggestions:

                st.markdown("### Suggested Next Words")

                for index, item in enumerate(suggestions):

                    col1, col2, col3 = st.columns([2, 2, 1])

                    with col1:
                        st.write(
                            f"**{index + 1}. {item['word']}**"
                        )

                    with col2:
                        st.progress(
                            item["confidence"] / 100
                        )

                    with col3:
                        st.write(
                            f"{item['confidence']}%"
                        )

                    if st.button(
                        f"Use '{item['word']}'",
                        key=f"suggestion_{index}"
                    ):

                        st.session_state.selected_suggestion = (
                            user_text + " " + item["word"]
                        )

                st.caption(
                    "Confidence represents the frequency "
                    "within the selected model context."
                )

            else:
                st.warning(
                    "No suggestions found. Try another phrase."
                )

        else:
            st.warning("Please enter a phrase.")

    if st.session_state.selected_suggestion:

        st.subheader("Selected Suggestion")

        st.code(st.session_state.selected_suggestion)

        st.caption(
            "Copy this phrase into the input field to continue."
        )


# ==========================================
# TEXT ANALYTICS
# ==========================================

elif page == "📊 Text Analytics":

    st.markdown(
        '<div class="section-heading">📊 Text Intelligence</div>',
        unsafe_allow_html=True
    )

    user_text = st.text_area(
        "Enter text for analysis",
        placeholder="Python is amazing. Python is useful.",
        height=150,
        key="analysis_input"
    )

    if st.button("📈 Analyze Text"):

        if user_text.strip():

            result = analyze_text(user_text)

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Total Words",
                result["total_words"]
            )

            col2.metric(
                "Unique Words",
                result["unique_words"]
            )

            col3.metric(
                "Sentences",
                result["total_sentences"]
            )

            col4.metric(
                "Average Length",
                result["average_word_length"]
            )

            st.divider()

            common_words = result["common_words"]

            if common_words:

                df = pd.DataFrame(
                    common_words,
                    columns=["Word", "Frequency"]
                )

                st.subheader("Most Common Words")

                fig = px.bar(
                    df,
                    x="Word",
                    y="Frequency",
                    color="Frequency",
                    text="Frequency",
                    color_continuous_scale="Blues",
                    title="Top 10 Word Frequencies"
                )

                fig.update_layout(
                    plot_bgcolor="white",
                    paper_bgcolor="white",
                    font_color="#173B75"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                st.subheader("Word Frequency Table")

                st.dataframe(
                    df,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    "⬇️ Download Analysis CSV",
                    data=df.to_csv(index=False).encode("utf-8"),
                    file_name="word_frequency_analysis.csv",
                    mime="text/csv"
                )

        else:
            st.warning("Please enter some text.")


# ==========================================
# CORRECTION HISTORY
# ==========================================

elif page == "📁 Correction History":

    st.markdown(
        '<div class="section-heading">📁 Correction History</div>',
        unsafe_allow_html=True
    )

    history = st.session_state.correction_history

    if history:

        df = pd.DataFrame(history)

        st.metric(
            "Total Texts Corrected",
            len(history)
        )

        st.metric(
            "Total Spelling Corrections",
            df["Corrections"].sum()
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "⬇️ Download History CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="correction_history.csv",
            mime="text/csv"
        )

        if st.button("Clear Correction History"):

            st.session_state.correction_history = []

            st.rerun()

    else:

        st.info(
            "No correction history yet. "
            "Visit Autocorrect and correct some text first."
        )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:#526783;">
        🧠 Smart Typing Assistant |
        Built with Python, Streamlit and NLP
    </div>
    """,
    unsafe_allow_html=True
)
