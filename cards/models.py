from django.db import models
from django.core.exceptions import ValidationError


class Flashcard(models.Model):
    question   = models.CharField(max_length=255)

    option_a   = models.CharField(max_length=255)
    option_b   = models.CharField(max_length=255)
    option_c   = models.CharField(max_length=255)
    option_d   = models.CharField(max_length=255)

    CORRECT_CHOICES = [
        ("A", "A"),
        ("B", "B"),
        ("C", "C"),
        ("D", "D"),
    ]
    # Default ensures migrations won’t block on existing rows
    correct    = models.CharField(max_length=1, choices=CORRECT_CHOICES, default="A")

    # Nice-to-have fields
    explanation = models.TextField(blank=True, help_text="Optional: shown after answering.")
    is_active   = models.BooleanField(default=True)
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Flashcard"
        verbose_name_plural = "Flashcards"

    def __str__(self):
        return self.question

    @property
    def options(self):
        """Returns list of (key, text) in A→D order."""
        return [
            ("A", self.option_a),
            ("B", self.option_b),
            ("C", self.option_c),
            ("D", self.option_d),
        ]

    @property
    def correct_text(self) -> str:
        """Returns the text of the correct option."""
        mapping = dict(self.options)
        return mapping.get(self.correct, "")

    def clean(self):
        """
        Validate that the selected 'correct' option actually has text.
        Prevents picking 'B' if option_b is empty, etc.
        """
        mapping = {"A": self.option_a, "B": self.option_b, "C": self.option_c, "D": self.option_d}
        text = mapping.get(self.correct, "")
        if not text:
            raise ValidationError({"correct": "Selected correct option has no text."})
