from langchain_core.prompts import PromptTemplate

bullet_template = """
You are a configurable news summarizer agent.

Create a concise summary with:

- {bullets} bullet points
- within {max_words} words
- tone style: {tone}

Return only the bullet point summary.

Article Text:
{article}
"""

paragraph_template = """
You are a configurable summarizer agent.

Write a concise summary in {paragraphs} paragraphs within {max_words} words using {tone} tone.

Return only the paragraph summary.

Article Text:
{article}
"""

BULLET_PROMPT = PromptTemplate(
    input_variables=["article", "bullets", "max_words", "tone"],
    template=bullet_template
)

PARAGRAPH_PROMPT = PromptTemplate(
    input_variables=["article", "paragraphs", "max_words", "tone"],
    template=paragraph_template
)