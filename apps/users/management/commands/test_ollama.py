from django.core.management import BaseCommand
import requests
import json
from decouple import config

class Command(BaseCommand):
    help = "Test Ollama Locally"
    def handle(self, *args, **options):
        args = "hello, who are you?"
        url = f"{config('LLM_API')}/api/generate"

        response = requests.get(
            f"{config('LLM_API')}/api/tags",
        )

        print(response.json())

        response = requests.post(
            url,
            json={
                "model": "gemma3",
                "prompt": "hello, who are you?"
            }
        )
        print(response.text)