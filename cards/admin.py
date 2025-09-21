from django.contrib import admin
from .models import Flashcard # Import the Flashcard model

@admin.register(Flashcard) #  Register the Flashcard model with the admin site
class FlashcardAdmin(admin.ModelAdmin):
    list_display  = ("question", "correct", "is_active", "created_at")
    list_filter   = ("is_active", "correct", "created_at")
    search_fields = ("question", "option_a", "option_b", "option_c", "option_d", "explanation")