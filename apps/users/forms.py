from allauth.account.forms import SignupForm
from django import forms

from apps.users.constants import TeachingLevelEnum, TeachingToolsEnum


class UserSignupForm(SignupForm):
    first_name = forms.CharField(max_length=255, label="First Name")
    last_name = forms.CharField(max_length=255, label="Last Name")
    email = forms.EmailField(max_length=255, label="Email")
    phone = forms.IntegerField(label="Phone Number")
    profile_picture = forms.ImageField(label="Profile Picture")
    institution = forms.CharField(max_length=255, label="Institution")
    teaching_level = forms.ChoiceField(choices=TeachingLevelEnum.choices)
    technologies_used = forms.ChoiceField(choices=TeachingToolsEnum.choices)