from django.contrib import admin

from publications.models import Publication


@admin.register(Publication)
class PublicationsAdmin(admin.ModelAdmin):
    list_display = (
        "id", "title", 'content', 'video_url',
        'is_paid', 'views_count', 'created_at',
        'updated_at', 'author'
    )
    search_fields = ("title", "created_at")
