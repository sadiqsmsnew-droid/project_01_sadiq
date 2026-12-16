from django.contrib import admin
from .models import Profile, Skill, Experience, Project, Education, Certification, ContactMessage

admin.site.site_header = "Senior Developer Portfolio Administration"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your public portfolio"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "professional_title", "email", "is_available")
    fieldsets = (
        ("Personal & Professional Details", {"fields": ("full_name", "professional_title", "headline", "introduction", "about", "years_experience", "is_available")}),
        ("Images & Resume", {"fields": ("profile_photo", "resume")}),
        ("Contact & Social Links", {"fields": ("email", "phone", "location", "linkedin_url", "github_url", "website_url")}),
    )

    def has_add_permission(self, request):
        return not Profile.objects.exists()


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "proficiency", "display_order")
    list_filter = ("category",)
    search_fields = ("name",)
    list_editable = ("proficiency", "display_order")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("job_title", "company", "start_date", "end_date", "is_current")
    list_filter = ("is_current",)
    search_fields = ("job_title", "company")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "display_order")
    list_filter = ("featured",)
    search_fields = ("title", "technologies")
    list_editable = ("featured", "display_order")


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "start_year", "end_year")
    search_fields = ("qualification", "institution")


@admin.register(Certification)
class CertificationAdmin(admin.ModelAdmin):
    list_display = ("name", "issuer", "issue_date")
    search_fields = ("name", "issuer")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    search_fields = ("name", "email", "subject", "message")
    readonly_fields = ("name", "email", "subject", "message", "created_at")
    list_editable = ("is_read",)
