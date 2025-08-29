from datetime import timedelta
from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.db import models
from django_ckeditor_5.fields import CKEditor5Field
from parler.models import TranslatableModel, TranslatedFields
from multiselectfield import MultiSelectField
from django.utils import timezone
from apps.common.utils import search_google, search_youtube
from apps.users.constants import TeachingLevelEnum, TeachingToolsEnum
from django.utils.text import gettext_lazy as _
from django.conf import settings
from django.db import models


# Create your models here.
nepali_number_validator = RegexValidator(
    r"^(97\d{8}|98\d{8}|0\d{8})$",
    "Please enter a valid Nepali phone number."
)

class UserSearchResults(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tool = models.CharField(_("Tool"), max_length=255)
    results = models.JSONField(default=list)
    last_fetched = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        return timezone.now() - self.last_fetched > timedelta(days=30)


class UserProfile(TranslatableModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    translations = TranslatedFields(
        phone_number=models.CharField(_("Phone Number"), max_length=13, unique=True,
                                      validators=[nepali_number_validator, ]),
        profile_picture=models.ImageField(_("Profile Picture"), upload_to="users/profile/", blank=True, null=True),
        institution=models.CharField(_("Institution"), max_length=255),
        teaching_level=models.CharField(_("Teaching Level"), choices=TeachingLevelEnum.choices),
        technologies_used=MultiSelectField(_("Technologies Used"), choices=TeachingToolsEnum.choices, max_length=255),
    )

    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"

    @property
    def full_name(self):
        if self.user.first_name and self.user.last_name:
            return f"{self.user.first_name} {self.user.last_name}"
        else:
            return self.user.username

    def __str__(self):
        return self.full_name

    def fetch_teacher_resources(self, keywords=None):
        if keywords is None:
            keywords = []

        resources = {}

        for tech in self.technologies_used:
            label = TeachingToolsEnum(tech).label

            # Include additional keywords in the search query
            keyword_str = " ".join(keywords)
            query = f"{label} learning resources {keyword_str}".strip()

            cached = UserSearchResults.objects.filter(user=self.user, tool=label).first()
            if cached and not cached.is_expired():
                resources[label] = cached.results
            else:
                new_results = {
                    "google": search_google(query),
                    "youtube": search_youtube(query)
                }

                if cached:
                    cached.results = new_results
                    cached.last_fetched = timezone.now()
                    cached.save()
                else:
                    UserSearchResults.objects.create(
                        user=self.user,
                        tool=label,
                        results=new_results,
                        last_fetched=timezone.now()
                    )

                resources[label] = new_results

        return resources


class TeacherAssessment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    word_confidence = models.IntegerField()
    excel_confidence = models.IntegerField()
    zoom_confidence = models.IntegerField()
    lms_confidence = models.IntegerField()
    troubleshooting_confidence = models.IntegerField()

    excel_question = models.BooleanField()
    zoom_question = models.BooleanField()

    word_practical = CKEditor5Field(blank=True, null=True)
    word_task_done = models.BooleanField(default=False)

    total_score = models.IntegerField(blank=True, null=True)
    level = models.CharField(max_length=20, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_score(self):
        self_score = sum([
            self.word_confidence,
            self.excel_confidence,
            self.zoom_confidence,
            self.lms_confidence,
            self.troubleshooting_confidence,
        ])

        knowledge_score = sum([
            self.excel_question,
            self.zoom_question,
        ])

        practical_score = sum([
            2 if self.word_task_done else 1,
        ])

        self.total_score = self_score + knowledge_score + practical_score

        if self.total_score <= 12:
            self.level = "Beginner"
        elif self.total_score <= 22:
            self.level = "Intermediate"
        else:
            self.level = "Advanced"
