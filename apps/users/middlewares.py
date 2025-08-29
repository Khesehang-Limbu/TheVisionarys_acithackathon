from django.urls import reverse
from django.shortcuts import redirect


class AssessmentCheckMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.user.is_authenticated:
            return self.get_response(request)

        if request.path.startswith('/admin/'):
            return self.get_response(request)

        assessment_url = reverse("users:assessment")
        if request.path == assessment_url:
            return self.get_response(request)

        if not request.user.teacherassessment_set.exists():
            return redirect("users:assessment")

        return self.get_response(request)