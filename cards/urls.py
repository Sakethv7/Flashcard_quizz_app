from django.urls import path
from . import views

app_name = "cards"

urlpatterns = [
    path("", views.start_page, name="start"),       # landing page
    path("begin/", views.start_quiz, name="begin"), # initializes session
    path("question/", views.question_view, name="question"),
    path("answer/", views.answer_view, name="answer"),
    path("result/", views.result_view, name="result"),
]
