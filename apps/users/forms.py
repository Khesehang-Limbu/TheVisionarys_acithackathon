from allauth.account.forms import SignupForm, LoginForm
from django import forms
from django.utils.translation import gettext_lazy as _
from django_ckeditor_5.widgets import CKEditor5Widget

from apps.users.constants import TeachingLevelEnum, TeachingToolsEnum
from apps.users.models import nepali_number_validator, UserProfile
from .models import TeacherAssessment

class UserSignupForm(SignupForm):
    first_name = forms.CharField(max_length=255, label=_("First Name"))
    last_name = forms.CharField(max_length=255, label=_("Last Name"))
    email = forms.EmailField(max_length=255, label=_("Email"))
    phone = forms.IntegerField(label=_("Phone Number"))
    profile_picture = forms.ImageField(label=_("Profile Picture"), required=False)
    institution = forms.CharField(max_length=255, label=_("Institution"))
    teaching_level = forms.ChoiceField(choices=TeachingLevelEnum.choices, label=_("Teaching Level"))
    technologies_used = forms.MultipleChoiceField(choices=TeachingToolsEnum.choices,
                                                  widget=forms.CheckboxSelectMultiple, label=_("Technologies Used"))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["first_name"].widget.attrs["placeholder"] = "First Name"
        self.fields["last_name"].widget.attrs["placeholder"] = "Last Name"
        self.fields["email"].widget.attrs["placeholder"] = "Email"
        self.fields["phone"].widget.attrs["placeholder"] = "Phone Number"
        self.fields["institution"].widget.attrs["placeholder"] = "Your Institution"

        for name, field in self.fields.items():
            if not name == "technologies_used":
                field.widget.attrs["class"] = "form-control"

    def save(self, request):
        user = super().save(request)

        profile, created = UserProfile.objects.get_or_create(user=user)

        profile.phone_number = self.cleaned_data.get("phone")
        profile.profile_picture = self.cleaned_data.get("profile_picture")
        profile.institution = self.cleaned_data.get("institution")
        profile.teaching_level = self.cleaned_data.get("teaching_level")
        profile.technologies_used = self.cleaned_data.get("technologies_used")

        profile.save()

        return user


class UserLoginForm(LoginForm):
    pass


class TeacherAssessmentForm(forms.ModelForm):
    class Meta:
        model = TeacherAssessment
        exclude = ("user", "total_score", "level", "created_at", "word_task_done", )

        widgets = {
            "word_confidence": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 5}),
            "excel_confidence": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 5}),
            "zoom_confidence": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 5}),
            "lms_confidence": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 5}),
            "troubleshooting_confidence": forms.NumberInput(attrs={"class": "form-control", "min": 1, "max": 5}),

            "excel_question": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "zoom_question": forms.CheckboxInput(attrs={"class": "form-check-input"}),

            "word_practical": CKEditor5Widget(attrs={"class": "django_ckeditor_5"}, config_name='default'),
        }

        labels = {
            "word_confidence": "Confidence in Microsoft Word (1–5)",
            "excel_confidence": "Confidence in Microsoft Excel (1–5)",
            "zoom_confidence": "Confidence in Zoom (1–5)",
            "lms_confidence": "Confidence in Learning Management System (LMS) usage (1–5)",
            "troubleshooting_confidence": "Confidence in Troubleshooting (1–5)",

            "excel_question": "Can you create a simple SUM formula in Excel?",
            "zoom_question": "Do you know how to schedule a Zoom meeting?",

            "word_practical": "Word Task: Write Hello World and apply bold + underline formatting to the word."
        }

        def save(self, commit=True):
            instance = super().save(commit=False)
            if instance.word_practical and instance.word_practical == "<i><strong>Hello World</strong></i>":
                instance.word_task_done = True

            if commit:
                instance.save()

            return instance


