# Create your views here.
from django.shortcuts import redirect, render

from apps.users.forms import TeacherAssessmentForm


def assessment_view(request):
    if hasattr(request.user, "assessment"):
        return redirect("dashboard")  # already done

    if request.method == "POST":
        form = TeacherAssessmentForm(request.POST)
        if form.is_valid():
            assessment = form.save(commit=False)
            assessment.user = request.user
            assessment.calculate_score()
            assessment.save()
            return redirect("pages:dashboard")
    else:
        form = TeacherAssessmentForm()

    return render(request, "pages/assessment_form.html", {"form": form})