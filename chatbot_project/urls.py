from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from chatbot.views import chat_page, chat_api

urlpatterns = [
    path("admin/", admin.site.urls),
    path("chat/", chat_page, name="chat"),
    path("chat/api/", chat_api, name="chat_api"),
    path("", lambda request: redirect("chat")),  # Redirect root → /chat/
]
