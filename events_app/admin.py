from django.contrib import admin
from django.utils import timezone
from .models import Category, Event


@admin.action (description = 'Mark selected events as approved')
def approve(modeladmin, request, queryset):
    queryset.update(is_approved = True)
    queryset.approved_at = timezone.now()

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "category",
        "start_datetime",
        "end_datetime",
        "is_approved",
        "approved_at",
    )

    list_filter = ("is_approved", "category")
    search_fields = ("title", "description", "location", "contact_name")
    actions = [approve]   #batch approve dropdwon


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "description")