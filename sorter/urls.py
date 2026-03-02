from django.urls import path
from .views import SortCharactersWebhook

urlpatterns = [
    path("sort/", SortCharactersWebhook.as_view(), name="sort"),
]