# cards/views.py
import random
from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import Flashcard

QUIZ_LENGTH = 5  # number of questions per quiz

def start_page(request):
    """Show the landing page with a Start button."""
    return render(request, "cards/start.html")

def start_quiz(request):
    """Initialize a new quiz session and redirect to the first question."""
    ids = list(Flashcard.objects.filter(is_active=True).values_list("id", flat=True))
    if not ids:
        return render(request, "cards/result.html", {"score": 0, "total": 0})

    random.shuffle(ids)
    ids = ids[:QUIZ_LENGTH] if len(ids) >= QUIZ_LENGTH else ids

    request.session["card_ids"] = ids
    request.session["idx"] = 0
    request.session["score"] = 0
    # Clear any existing flash messages
    request.session.pop("flash", None)
    return redirect("cards:question")

def _current_card(request):
    """Return the current Flashcard or None if finished."""
    ids = request.session.get("card_ids", [])
    idx = request.session.get("idx", 0)
    if idx >= len(ids):
        return None
    return Flashcard.objects.get(id=ids[idx])

@require_http_methods(["GET"])
def question_view(request):
    card = _current_card(request)
    if not card:
        return redirect("cards:result")

    # Use the predefined options from the model
    choices = card.options  # This returns [("A", text_a), ("B", text_b), ...]

    # Don't show any flash messages on question page
    return render(request, "cards/question.html", {
        "qnum": request.session.get("idx", 0) + 1,
        "qtotal": len(request.session.get("card_ids", [])),
        "card": card,
        "choices": choices,
    })

@require_http_methods(["POST"])
def answer_view(request):
    selected = (request.POST.get("choice") or "").strip()  # This will be "A", "B", "C", or "D"
    card = _current_card(request)
    if not card:
        return redirect("cards:result")

    # Check if answer is correct
    is_correct = selected == card.correct
    if is_correct:
        request.session["score"] = request.session.get("score", 0) + 1

    # Move to next question
    current_idx = request.session.get("idx", 0)
    request.session["idx"] = current_idx + 1

    # Show feedback page with the result
    return render(request, "cards/feedback.html", {
        "card": card,
        "selected": selected,
        "is_correct": is_correct,
        "correct_answer": card.correct,
        "correct_text": card.correct_text,
        "explanation": card.explanation,
        "qnum": current_idx + 1,  # Current question number
        "qtotal": len(request.session.get("card_ids", [])),
        "is_last_question": (current_idx + 1) >= len(request.session.get("card_ids", [])),
    })

def result_view(request):
    score = request.session.get("score", 0)
    total = len(request.session.get("card_ids", []))
    for k in ("card_ids", "idx", "score"):  # Clear all quiz session data
        request.session.pop(k, None)
    return render(request, "cards/result.html", {"score": score, "total": total})