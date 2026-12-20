
import streamlit as st
import pandas as pd

from transformers import pipeline
from analyzer import analyze_text


st.set_page_config(
    page_title="AI Content Analyzer",
    page_icon="🤖",
    layout="wide"
)


@st.cache_resource
def load_ai_model():
    return pipeline(
        "text-classification",
        model="cardiffnlp/twitter-xlm-roberta-base-sentiment",
        tokenizer="cardiffnlp/twitter-xlm-roberta-base-sentiment"
    )


st.title("🤖 AI Content Analyzer")
st.subheader("Intelligent text analysis using NLP")

st.markdown(
    "Analyze your texts with artificial intelligence, "
    "extract keywords and discover their sentiment."
)

st.divider()

text = st.text_area(
    "Enter your text",
    placeholder="Write or paste your text here...",
    height=220
)

if st.button("Analyze text", type="primary"):

    if not text.strip():
        st.warning("Please enter some text first.")

    else:
        with st.spinner("Artificial intelligence is analyzing your text..."):

            try:
                statistics = analyze_text(text)
                model = load_ai_model()

                # The model accepts limited input length.
                sentiment = model(text[:1000])[0]

                label = sentiment["label"].upper()
                score = sentiment["score"]

                labels = {
                    "LABEL_0": "Negative",
                    "LABEL_1": "Neutral",
                    "LABEL_2": "Positive"
                }

                sentiment_name = labels.get(label, label)

                st.success("Analysis completed!")

                st.header("📊 Text statistics")

                col1, col2, col3, col4 = st.columns(4)

                col1.metric(
                    "Total words",
                    statistics["total_words"]
                )

                col2.metric(
                    "Unique words",
                    statistics["unique_words"]
                )

                col3.metric(
                    "Sentences",
                    statistics["total_sentences"]
                )

                col4.metric(
                    "Average word length",
                    statistics["average_word_length"]
                )

                st.divider()

                st.header("🧠 AI sentiment analysis")

                st.metric(
                    "Detected sentiment",
                    sentiment_name,
                    f"{score:.1%} confidence"
                )

                st.progress(float(score))

                st.caption(
                    "The sentiment model analyzes up to the first "
                    "1,000 characters of the submitted text."
                )

                st.divider()

                st.header("🔑 Most important keywords")

                keywords = statistics["keywords"]

                if keywords:
                    dataframe = pd.DataFrame(
                        keywords,
                        columns=["Keyword", "Frequency"]
                    )

                    st.bar_chart(
                        dataframe.set_index("Keyword")
                    )

                    st.dataframe(
                        dataframe,
                        use_container_width=True,
                        hide_index=True
                    )
                else:
                    st.info("No significant keywords found.")

            except Exception as error:
                st.error(
                    "The analysis could not be completed. "
                    "Check your internet connection and dependencies."
                )
                st.exception(error)


st.divider()

st.caption(
    "AI Content Analyzer | Natural Language Processing Project"
)
