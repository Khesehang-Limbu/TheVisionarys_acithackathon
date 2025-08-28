from django.contrib.auth import get_user_model
from django.db.models import signals
from django.dispatch import receiver

from apps.users.models import UserProfile

User = get_user_model()

@receiver(signals.post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)