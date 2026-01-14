from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import InterviewSession, InterviewQuestion, InterviewAnswer
from .ai_engine import generate_question, evaluate_answer

def start_interview(request):
    topic = request.GET.get("topic", "Machine Learning")
    difficulty = request.GET.get("difficulty", "easy")

    session = InterviewSession.objects.create(
        topic=topic,
        difficulty=difficulty
    )

    question_text = generate_question(topic, difficulty)

    question = InterviewQuestion.objects.create(
        session=session,
        question_text=question_text
    )

    return JsonResponse({
        "session_id": session.id,
        "question_id": question.id,
        "question": question_text
    })


def submit_answer(request):
    question_id = request.GET.get("question_id")
    user_answer = request.GET.get("answer")

    question = InterviewQuestion.objects.get(id=question_id)

    evaluation = evaluate_answer(question.question_text, user_answer)

    # Extract score (simple)
    score = int(evaluation.split("Score:")[1].split("\n")[0].strip())

    InterviewAnswer.objects.create(
        question=question,
        user_answer=user_answer,
        score=score,
        feedback=evaluation
    )

    return JsonResponse({
        "evaluation": evaluation,
        "score": score
    })
