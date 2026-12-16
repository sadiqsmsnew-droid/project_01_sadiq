# Generated for the portfolio application.
import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(default="Your Name", max_length=120)),
                ("professional_title", models.CharField(default="Senior Software Developer", max_length=180)),
                ("headline", models.CharField(blank=True, max_length=220)),
                ("introduction", models.TextField(blank=True)),
                ("about", models.TextField(blank=True)),
                ("profile_photo", models.ImageField(blank=True, null=True, upload_to="profile/")),
                ("resume", models.FileField(blank=True, null=True, upload_to="resume/")),
                ("email", models.EmailField(blank=True, max_length=254)),
                ("phone", models.CharField(blank=True, max_length=40)),
                ("location", models.CharField(blank=True, max_length=120)),
                ("linkedin_url", models.URLField(blank=True)),
                ("github_url", models.URLField(blank=True)),
                ("website_url", models.URLField(blank=True)),
                ("years_experience", models.PositiveIntegerField(default=0)),
                ("is_available", models.BooleanField(default=True)),
            ],
            options={"verbose_name": "Profile", "verbose_name_plural": "Profile"},
        ),
        migrations.CreateModel(
            name="Skill",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=80)),
                ("category", models.CharField(choices=[("backend", "Backend"), ("frontend", "Frontend"), ("database", "Database"), ("cloud", "Cloud & DevOps"), ("tools", "Tools & Practices"), ("other", "Other")], default="other", max_length=20)),
                ("proficiency", models.PositiveSmallIntegerField(default=80, help_text="Enter a value from 0 to 100.")),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["display_order", "name"]},
        ),
        migrations.CreateModel(
            name="Experience",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("job_title", models.CharField(max_length=140)),
                ("company", models.CharField(max_length=140)),
                ("location", models.CharField(blank=True, max_length=120)),
                ("start_date", models.DateField()),
                ("end_date", models.DateField(blank=True, null=True)),
                ("is_current", models.BooleanField(default=False)),
                ("description", models.TextField()),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["-start_date", "display_order"]},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=140)),
                ("short_description", models.CharField(max_length=240)),
                ("description", models.TextField(blank=True)),
                ("image", models.ImageField(blank=True, null=True, upload_to="projects/")),
                ("technologies", models.CharField(blank=True, help_text="Separate technologies with commas.", max_length=250)),
                ("github_url", models.URLField(blank=True)),
                ("live_url", models.URLField(blank=True)),
                ("featured", models.BooleanField(default=False)),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["-featured", "display_order", "title"]},
        ),
        migrations.CreateModel(
            name="Education",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("qualification", models.CharField(max_length=160)),
                ("institution", models.CharField(max_length=160)),
                ("field_of_study", models.CharField(blank=True, max_length=140)),
                ("start_year", models.PositiveIntegerField()),
                ("end_year", models.PositiveIntegerField(blank=True, null=True)),
                ("result", models.CharField(blank=True, max_length=80)),
                ("description", models.TextField(blank=True)),
                ("display_order", models.PositiveIntegerField(default=0)),
            ],
            options={"ordering": ["-end_year", "display_order"]},
        ),
        migrations.CreateModel(
            name="Certification",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=160)),
                ("issuer", models.CharField(max_length=140)),
                ("issue_date", models.DateField(blank=True, null=True)),
                ("credential_url", models.URLField(blank=True)),
                ("image", models.ImageField(blank=True, null=True, upload_to="certifications/")),
            ],
            options={"ordering": ["-issue_date", "name"]},
        ),
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("email", models.EmailField(max_length=254)),
                ("subject", models.CharField(blank=True, max_length=180)),
                ("message", models.TextField()),
                ("created_at", models.DateTimeField(default=django.utils.timezone.now)),
                ("is_read", models.BooleanField(default=False)),
            ],
            options={"ordering": ["-created_at"]},
        ),
    ]
