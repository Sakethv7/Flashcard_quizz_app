
from django.contrib import admin # Import the admin module to manage the admin interface
from django.urls import path, include # include function to include other URL configurations

urlpatterns = [
    path('admin/', admin.site.urls),# Admin interface URL
    path("", include("cards.urls")), # Include the URLs from the cards app  # python allows trailing commas in lists for good practice and maintain consistency
]
