from django.contrib import admin
from .models import UserApprovalRequest


@admin.register(UserApprovalRequest)
class UserApprovalRequestAdmin(admin.ModelAdmin):
    list_display = ("user", "status", "created_at", "processed_at")
    list_filter = ("status",)
