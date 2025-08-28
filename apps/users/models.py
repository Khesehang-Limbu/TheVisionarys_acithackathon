from django.contrib.auth.models import User
from django.core.validators import RegexValidator
from django.db import models
from apps.users.constants import TeachingLevelEnum, TeachingToolsEnum

# Create your models here.
nepali_number_validator = RegexValidator(
    r"@(\+977)?[9][6-9]\d{8}gm",
    "Please Enter a Valid Nepali Phone Number"
)


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=13, unique=True, validators=[nepali_number_validator, ])
    profile_picture = models.ImageField(upload_to="users/profile/", blank=True, null=True)
    institution = models.CharField(max_length=255)
    teaching_level = models.CharField(choices=TeachingLevelEnum.choices)
    technologies_used = models.CharField(choices=TeachingToolsEnum.choices)

    @property
    def full_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    def __str__(self):
        return self.full_name