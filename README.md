Django Flashcard Quiz App

A web-based multiple-choice quiz application built with Django that provides instant feedback and automatic progression through questions.
Features

Interactive Quiz System: Multiple-choice questions with instant feedback
Smart Feedback: Visual highlighting of correct/incorrect answers with explanations
Auto-Progression: Automatically moves to next question after 3-second feedback display
Score Tracking: Real-time scoring with final results summary
Admin Management: Easy flashcard creation and management through Django admin interface
Responsive Design: Clean, modern UI that works across different devices
Educational Focus: Optional explanations to enhance learning from mistakes

Demo
The quiz flow:

Start page → Begin quiz
Multiple choice questions with custom options
Instant feedback with answer highlighting
Automatic progression (3-second timer)
Final results with score summary

Technology Stack

Backend: Django 4.2.24
Database: SQLite (default, easily configurable for PostgreSQL/MySQL)
Frontend: HTML, CSS, JavaScript
Styling: Custom CSS with responsive design

Installation
Prerequisites

Python 3.8+
pip

Quick Start

Clone the repository

bash   git clone https://github.com/Sakethv7/Flashcard_quizz_app.git
   cd Flashcard_quizz_app

Create virtual environment

bash   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # source .venv/bin/activate  # macOS/Linux

Install Django

bash   pip install django

Set up database

bash   python manage.py makemigrations
   python manage.py migrate

Create admin user

bash   python manage.py createsuperuser

Run the server

bash   python manage.py runserver

Access the application

Quiz: http://127.0.0.1:8000/
Admin: http://127.0.0.1:8000/admin/



Usage
Taking a Quiz

Visit the homepage and click "Start Quiz"
Answer multiple-choice questions by selecting A, B, C, or D
Receive instant feedback with correct answer highlighting
Automatic progression to next question after 3 seconds
View final score and results

Managing Flashcards

Access admin panel at /admin/
Navigate to "Flashcards" under CARDS section
Add new flashcards with:

Question text
Four multiple choice options (A, B, C, D)
Correct answer selection
Optional explanation
Active/inactive status



Project Structure
Flashcard_quizz_app/
├── cards/                    # Main Django app
│   ├── migrations/          # Database migrations
│   ├── templates/cards/     # HTML templates
│   │   ├── base.html       # Base template with styling
│   │   ├── start.html      # Quiz start page
│   │   ├── question.html   # Question display
│   │   ├── feedback.html   # Answer feedback
│   │   └── result.html     # Final results
│   ├── admin.py            # Admin interface config
│   ├── models.py           # Flashcard model
│   ├── urls.py             # App URL routing
│   └── views.py            # View logic
├── flashquiz/              # Django project settings
├── manage.py               # Django management script
└── README.md               # This file


Configuration
Quiz Settings
Modify QUIZ_LENGTH in cards/views.py to change number of questions per quiz (default: 5).
Database
The app uses SQLite by default. To use PostgreSQL or MySQL, update DATABASES in settings.py.
Key Components
Models

Flashcard: Stores questions, four options, correct answer, explanations, and metadata

Views

start_page: Landing page
start_quiz: Initialize quiz session
question_view: Display current question
answer_view: Process answers and show feedback
result_view: Display final results

Features

Session-based quiz state management
Instant visual feedback with color coding
Auto-advancing with countdown timer
Admin interface for easy content management

Development
Adding Questions
Use the Django admin interface for the easiest experience, or create fixtures for bulk imports.
Customizing Appearance
Modify the CSS in templates/cards/base.html to change colors, fonts, and layout.
Extending Functionality
The modular Django structure makes it easy to add features like:

User accounts and progress tracking
Question categories
Timed quizzes
Import/export functionality

Contributing

Fork the repository
Create a feature branch: git checkout -b feature-name
Make your changes and test thoroughly
Commit: git commit -m "Add feature description"
Push: git push origin feature-name
Submit a pull request

License
This project is open source and available under the MIT License.

Author
Saketh - GitHub Profile