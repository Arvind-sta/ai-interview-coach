QUESTION_PROMPT = """
You are an AI Interviewer.

Topic: {topic}
Difficulty: {difficulty}

Previously asked question:
{previous_question}

Now ask a NEW interview question on the same topic and difficulty.
The new question MUST be different from the previous one.
Do NOT repeat the same question.
"""


EVALUATION_PROMPT = """
You are an AI Interview Evaluator.

Question:
{question}

Candidate Answer:
{answer}

Give:
1. Score out of 10
2. Strengths
3. Weaknesses
4. Improvement suggestion

Respond in this format:
Score: X
Strengths: ...
Weaknesses: ...
Improvement: ...
"""
