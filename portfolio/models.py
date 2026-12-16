from django.db import models
from django.utils import timezone


class Profile(models.Model):
    full_name = models.CharField(max_length=120, default="Your Name")
    professional_title = models.CharField(max_length=180, default="Senior Software Developer")
    headline = models.CharField(max_length=220, blank=True)
    introduction = models.TextField(blank=True)
    about = models.TextField(blank=True)
    profile_photo = models.ImageField(upload_to="profile/", blank=True, null=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    location = models.CharField(max_length=120, blank=True)
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    website_url = models.URLField(blank=True)
    years_experience = models.PositiveIntegerField(default=0)
    is_available = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"

    def __str__(self):
        return self.full_name


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("backend", "Backend"),
        ("frontend", "Frontend"),
        ("database", "Database"),
        ("cloud", "Cloud & DevOps"),
        ("tools", "Tools & Practices"),
        ("other", "Other"),
    ]
    name = models.CharField(max_length=80)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="other")
    proficiency = models.PositiveSmallIntegerField(default=80, help_text="Enter a value from 0 to 100.")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "name"]

    def __str__(self):
        return self.name


class Experience(models.Model):
    job_title = models.CharField(max_length=140)
    company = models.CharField(max_length=140)
    location = models.CharField(max_length=120, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    is_current = models.BooleanField(default=False)
    description = models.TextField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-start_date", "display_order"]

    def __str__(self):
        return f"{self.job_title} — {self.company}"


class Project(models.Model):
    title = models.CharField(max_length=140)
    short_description = models.CharField(max_length=240)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=250, blank=True, help_text="Separate technologies with commas.")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-featured", "display_order", "title"]

    def __str__(self):
        return self.title


class Education(models.Model):
    qualification = models.CharField(max_length=160)
    institution = models.CharField(max_length=160)
    field_of_study = models.CharField(max_length=140, blank=True)
    start_year = models.PositiveIntegerField()
    end_year = models.PositiveIntegerField(blank=True, null=True)
    result = models.CharField(max_length=80, blank=True)
    description = models.TextField(blank=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["-end_year", "display_order"]

    def __str__(self):
        return f"{self.qualification} — {self.institution}"


class Certification(models.Model):
    name = models.CharField(max_length=160)
    issuer = models.CharField(max_length=140)
    issue_date = models.DateField(blank=True, null=True)
    credential_url = models.URLField(blank=True)
    image = models.ImageField(upload_to="certifications/", blank=True, null=True)

    class Meta:
        ordering = ["-issue_date", "name"]

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.subject or 'New message'}"
