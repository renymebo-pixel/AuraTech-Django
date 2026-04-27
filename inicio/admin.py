from django.contrib import admin
from .models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("nombre", "email", "fecha")
    list_filter = ("fecha",)
    search_fields = ("nombre", "email", "mensaje")
    readonly_fields = ("fecha",)
    date_hierarchy = "fecha"
    ordering = ("-fecha",)
