import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class UserApprovalRequest(models.Model):
    PENDING = "PENDING"
    APPROVED = "APPROVED"
    DENIED = "DENIED"

    STATUS_CHOICES = [
        (PENDING, "Pending"),
        (APPROVED, "Approved"),
        (DENIED, "Denied"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='approval_request')
    token = models.UUIDField(default=uuid.uuid4, unique=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    processed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"Approval for {self.user} [{self.status}]"
