from django.contrib import admin
from parler.admin import TranslatableAdmin

from apps.users.models import UserProfile, UserSearchResults, TeacherAssessment


# Register your models here.
class UserProfileAdmin(TranslatableAdmin):
    list_display = ["pk"]

admin.site.register(UserProfile, UserProfileAdmin)
admin.site.register(UserSearchResults)
admin.site.register(TeacherAssessment)