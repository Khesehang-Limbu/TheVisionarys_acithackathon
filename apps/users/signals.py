import requests
from django.contrib.auth import get_user_model
from django.db.models import signals
from django.dispatch import receiver
from decouple import config
import ast
import re
from apps.users.constants import TeacherProficiencyLevelDescriptionEnum
from apps.users.models import TeacherAssessment

User = get_user_model()

# @receiver(signals.post_save, sender=User)
# def create_user_profile(sender, instance, created, **kwargs):
#     if created:
#         UserProfile.objects.create(user=instance)

@receiver(signals.post_save, sender=TeacherAssessment)
def get_search_results_with_level(sender, instance, created, **kwargs):
    if created:
        user = instance.user
        url = f"{config('LLM_API')}/api/generate"

        response = requests.get(
            f"{config('LLM_API')}/api/tags",
        )

        prompt = TeacherProficiencyLevelDescriptionEnum(instance.level.lower()).label

        response = requests.post(
            url,
            json={
                "model": "gemma3",
                "prompt": prompt,
                "stream": False
            }
        )

        query_to_search = response.json()["response"]

        match = re.search(r'\[.*?\]', query_to_search, re.DOTALL)

        if match:
            try:
                keywords = ast.literal_eval(match.group())
            except (SyntaxError, ValueError):
                keywords = []
        else:
            keywords = []

        if not keywords:
            keywords.append(instance.level)

        keywords_str = ",".join(keywords)

        user.profile.fetch_teacher_resources(keywords=keywords_str)