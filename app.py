import streamlit as st
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
from prompts import BULLET_PROMPT, PARAGRAPH_PROMPT

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("API key missing in .env file")
    st.stop()

st.title("News Summarizer Agent 📰")

article_text = st.text_area("Paste your article here")

st.markdown("### Agent Configuration ⚙️")

# 1. Tone Style Dropdown
tone_style = st.selectbox(
    "Choose tone style",
    ["Neutral", "Technical", "Simple", "Critical"]
)

# 2. Output Format Dropdown
output_format = st.selectbox(
    "Choose output format",
    ["Bullet Points", "Paragraph Summary"]
)

# 3. Number of Bullets OR Paragraphs
summary_structure = None

if output_format == "Bullet Points":
    summary_structure = st.selectbox(
        "Select number of bullet points",
        [3, 4, 5, 6, 7, 8]
    )
else:
    summary_structure = st.selectbox(
        "Select number of paragraphs",
        [1, 2]
    )

# 4. Summary Length Dropdown
summary_length = st.selectbox(
    "Select summary length in words",
    [80, 120, 150, 200, 250]
)

# 5. Sentiment Checkbox
include_sentiment = st.checkbox("Show Sentiment Analysis", value=True)

# Initialize LLM
llm = ChatOpenAI(
    openai_api_key=api_key,
    model="gpt-3.5-turbo",
    temperature=0.3
)

if st.button("Generate Summary"):

    if not article_text.strip():
        st.warning("Please paste an article first")
        st.stop()

    # Build prompt dynamically
    if output_format == "Bullet Points":
        final_prompt = BULLET_PROMPT.format(
            article=article_text,
            bullets=summary_structure,
            max_words=summary_length,
            tone=tone_style
        )
    else:
        final_prompt = PARAGRAPH_PROMPT.format(
            article=article_text,
            paragraphs=summary_structure,
            max_words=summary_length,
            tone=tone_style
        )

    response = llm.invoke(final_prompt)

    st.subheader("🧾 Agent Output")
    st.write(response.content)

    # Sentiment appears only if checkbox selected
    if include_sentiment:
        sentiment_prompt = f"""
        You are a sentiment analysis assistant.
        Classify the sentiment of the following article as positive, negative, or neutral.

        Article Text:
        {article_text}
        """

        sentiment_res = llm.invoke(sentiment_prompt)

        st.subheader("Sentiment Result")
        st.write(sentiment_res.content)