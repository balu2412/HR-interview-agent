# HR Interview Agent

An AI-powered HR Interview Preparation Agent built using LangChain, LangGraph, and Google's Gemini model.

## Features

* Simulates a professional HR interview
* Asks interview questions one at a time
* Provides constructive feedback
* Maintains conversation memory
* Generates final interview evaluation
* Gives strengths, mistakes, blunders, and score

## Tech Stack

* Python
* LangChain
* LangGraph
* Google Gemini 2.5 Flash

## Installation

```bash
pip install langchain
pip install langgraph
pip install langchain-google-genai
pip install google-generativeai
```

## Setup

Add your Gemini API Key.

For Google Colab:

```python
from google.colab import userdata

api_key = userdata.get("apikey")
```

Store your API key in Colab Secrets using:

```text
apikey = YOUR_GEMINI_API_KEY
```

## Run

```bash
python hr_interview_agent.py
```

## Example

```text
Enter your name and role:
Charitha - AI Engineer

HR Agent:
Tell me about yourself.

Your Answer:
I am a software engineer...

HR Agent:
Good answer. You clearly explained...
Next Question:
Why do you want to join our company?
```

## Project Structure

```text
.
├── hr_interview_agent.py
├── README.md
└── requirements.txt
```

## Author

Charitha
