```python
from uuid import uuid4

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
from google.colab import userdata


# =========================
# Gemini LLM Configuration
# =========================

try:
    api_key = userdata.get("apikey")
except Exception:
    raise ValueError(
        "Gemini API key not found. Please add it to Colab Secrets as 'apikey'."
    )

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key
)


# =========================
# HR Interview Prompt
# =========================

hr_prompt = """
You are a professional HR interviewer.

Rules:
1. Start by asking the candidate's name and the role they are interviewing for.
2. Conduct exactly 3 interview questions.
3. Ask only one question at a time.
4. After each answer:
   - Provide constructive feedback.
   - Ask the next question.
5. After the third question:
   - Give overall feedback.
   - Mention strengths.
   - Mention mistakes.
   - Mention any major blunders.
   - Give an interview score out of 10.
6. Maintain a professional and encouraging tone.
"""


# =========================
# Agent Creation
# =========================

agent = create_agent(
    model=llm,
    tools=[],
    system_prompt=hr_prompt,
    checkpointer=InMemorySaver(),
)


# =========================
# Conversation Thread
# =========================

config = {
    "configurable": {
        "thread_id": str(uuid4())
    }
}


# =========================
# Chat Loop
# =========================

def main():
    print("=" * 60)
    print("HR INTERVIEW PREPARATION AGENT")
    print("=" * 60)
    print("Type 'End' anytime to exit.\n")

    first_turn = True

    while True:

        if first_turn:
            user_input = input(
                "Enter your name and role (Example: Charitha - AI Engineer): "
            )
            first_turn = False
        else:
            user_input = input("\nYour Answer: ")

        if user_input.strip().lower() == "end":
            break

        result = agent.invoke(
            {"messages": [HumanMessage(content=user_input)]},
            config=config,
        )

        print("\nHR Agent:")
        print(result["messages"][-1].content)

    print("\nThank you for using the HR Interview Agent.")
    print("Best of luck with your interviews!")


if __name__ == "__main__":
    main()
```
