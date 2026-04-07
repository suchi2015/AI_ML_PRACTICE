from django.urls import path
from .views import ask_chatbot
from .views import ask_Llama_chatbot

urlpatterns=[
    path("ask/",ask_chatbot),
    path("ask_llama/", ask_Llama_chatbot)
]