from django.db.models import TextChoices
from django.utils.text import gettext_lazy as _

class TeachingLevelEnum(TextChoices):
    PRIMARY = "primary", _("Primary")
    LOWER_SECONDARY = "lower_secondary", _("Lower Secondary")
    SECONDARY = "secondary", _("Secondary")
    HIGHER_SECONDARY = "higher_secondary", _("Higher Secondary")


class TeachingToolsEnum(TextChoices):
    MICROSOFT_POWERPOINT = "MS_POWERPOINT", _("Microsoft PowerPoint")
    GOOGLE_SLIDES = "GOOGLE_SLIDES", _("Google Slides")
    MICROSOFT_WORD = "MS_WORD", _("Microsoft Word")
    GOOGLE_DOCS = "GOOGLE_DOCS", _("Google Docs")
    MICROSOFT_EXCEL = "MS_EXCEL", _("Microsoft Excel")
    GOOGLE_SHEETS = "GOOGLE_SHEETS", _("Google Sheets")
    GOOGLE_CLASSROOM = "GOOGLE_CLASSROOM", _("Google Classroom")
    MICROSOFT_TEAMS = "MS_TEAMS", _("Microsoft Teams")
    ZOOM = "ZOOM", _("Zoom")
    GOOGLE_MEET = "GOOGLE_MEET", _("Google Meet")
    GOOGLE_FORMS = "GOOGLE_FORMS", _("Google Forms")
    KAHOOT = "KAHOOT", _("Kahoot")
    TURNITIN = "TURNITIN", _("Turnitin")
    GRAMMARLY = "GRAMMARLY", _("Grammarly")


class TeacherProficiencyLevelDescriptionEnum(TextChoices):
    BEGINNER = "beginner", """I have a description of a software proficiency level. I want to extract **only the relevant keywords** that indicate the skill level beginner. Ignore all extra text, explanations, or examples. Output the keywords as a **Python list of strings**. Only include words or short phrases that describe the skill level. Description: "Hello, I'm a beginner in using softwares that are used in schools and colleges. I want to find tutorial content that matches my skill level." Respond only with the Python list."""
    INTERMEDIATE = "intermediate", """I have a description of a software proficiency level. I want to extract **only the relevant keywords** that indicate the skill level intermediate. Ignore all extra text, explanations, or examples. Output the keywords as a **Python list of strings**. Only include words or short phrases that describe the skill level. Description: "Hello, I'm a beginner in using softwares that are used in schools and colleges. I want to find tutorial content that matches my skill level." Respond only with the Python list."""
    ADVANCED = "advanced", """I have a description of a software proficiency level. I want to extract **only the relevant keywords** that indicate the skill level advanced. Ignore all extra text, explanations, or examples. Output the keywords as a **Python list of strings**. Only include words or short phrases that describe the skill level. Description: "Hello, I'm a beginner in using softwares that are used in schools and colleges. I want to find tutorial content that matches my skill level." Respond only with the Python list."""