from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView

from apps.users.constants import TeachingToolsEnum
from apps.users.forms import UserSignupForm, UserLoginForm


# Create your views here.
class HomePageView(TemplateView):
    template_name = "pages/index.html"

    def dispatch(self, request, *args, **kwargs):
        if self.request.user.is_authenticated:
            return redirect("pages:dashboard")
        return self.render_to_response()

    def get_context_data(self, **kwargs):
        context = super(HomePageView, self).get_context_data(**kwargs)

        signup_form = UserSignupForm()
        login_form = UserLoginForm()

        context.update({
            "signup_form": signup_form,
            "login_form": login_form,
        })

        if self.request.user.is_authenticated:
            teacher = self.request.user
            resources = teacher.profile.fetch_teacher_resources()

        return context

class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = "pages/dashboard.html"
    login_url = reverse_lazy("pages:home")

    def get_context_data(self, **kwargs):
        context = super(DashboardView, self).get_context_data(**kwargs)

        resources = self.request.user.profile.fetch_teacher_resources()
        user = self.request.user.profile
        technologies = []

        for tool in user.technologies_used:
            label = TeachingToolsEnum(tool).label
            technologies.append(label)

        queried_tool = self.request.GET.get("queried_tool")
        if not queried_tool:
            videos = resources[technologies[0]]["youtube"]
            blogs = resources[technologies[0]]["google"]
        else:
            videos = resources[queried_tool]["youtube"]
            blogs = resources[queried_tool]["google"]

        context.update({
            "user": user,
            "videos": videos,
            "blogs": blogs,
            "technologies": technologies,
        })

        return context