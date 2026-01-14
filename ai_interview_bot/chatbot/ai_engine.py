import os
from dotenv import load_dotenv
from openai import OpenAI
from .prompts import QUESTION_PROMPT, EVALUATION_PROMPT

# Load env once
load_dotenv()


def get_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("❌ OPENAI_API_KEY not found in environment")
    return OpenAI(api_key=api_key)


def generate_question(topic, difficulty, previous_question="None"):
    client = get_openai_client()

    prompt = QUESTION_PROMPT.format(
        topic=topic,
        difficulty=difficulty,
        previous_question=previous_question
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content



def evaluate_answer(question, answer):
    client = get_openai_client()

    prompt = EVALUATION_PROMPT.format(
        question=question,
        answer=answer
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content
