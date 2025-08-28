from django.contrib import admin

from apps.users.models import UserProfile


# Register your models here.
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ["full_name"]


admin.site.register(UserProfile, UserProfileAdmin)