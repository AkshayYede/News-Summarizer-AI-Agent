# 📰 News Summarizer Agent

## Project Overview

This project is a simple AI agent that generates configurable summaries from news articles.
Users can choose exactly how they want the output to appear, and the agent adapts instantly using LangChain prompt templates.

The goal of this agent is to help readers quickly extract the essence of long articles in a flexible, user-driven manner.

---

## Features

* Accepts any pasted news article text
* Dynamic summary generation with options:

  * bullet point format
  * paragraph format
* Customizable output length
* Adjustable tone style
* Sentiment analysis displayed conditionally

---

## Technology Stack

* **Python**
* **Streamlit** for user interface
* **LangChain** for prompt management
* **OpenAI GPT model** for language processing
* **python-dotenv** for secure API key storage

---

## How the Agent Works

The application uses LangChain `PromptTemplate` objects to construct prompts dynamically based on user preferences selected in the UI.

### Available Summary Modes

| Mode              | Behavior                                   |
| ----------------- | ------------------------------------------ |
| Bullet Points     | Agent returns concise bullet point summary |
| Paragraph Summary | Agent returns one or two paragraphs        |

Additional features such as sentiment analysis run only if the checkbox is enabled, and the number of bullet points control appears only in bullet mode.