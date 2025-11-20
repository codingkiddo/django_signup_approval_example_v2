from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden

from .forms import SignupForm
from .models import UserApprovalRequest
from .email_utils import send_user_approval_email


def signup(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            # create approval request
            approval = UserApprovalRequest.objects.create(user=user)
            # send email to admin
            send_user_approval_email(approval)
            return render(request, "accounts/signup_pending.html", {"user": user})
    else:
        form = SignupForm()
    return render(request, "accounts/signup.html", {"form": form})


def _process_approval(request, token, action):
    approval = get_object_or_404(UserApprovalRequest, token=token)

    # Already processed?
    if approval.status != UserApprovalRequest.PENDING:
        return render(
            request,
            "accounts/approval_already_processed.html",
            {"approval": approval},
            status=400,
        )

    user = approval.user

    if action == "approve":
        approval.status = UserApprovalRequest.APPROVED
        approval.processed_at = timezone.now()
        approval.save(update_fields=["status", "processed_at"])

        user.is_active = True
        user.save(update_fields=["is_active"])

        return render(
            request,
            "accounts/approval_result.html",
            {"approval": approval, "action": "approved"},
        )

    elif action == "deny":
        approval.status = UserApprovalRequest.DENIED
        approval.processed_at = timezone.now()
        approval.save(update_fields=["status", "processed_at"])

        # here we keep the user but inactive; you could also delete
        user.is_active = False
        user.save(update_fields=["is_active"])

        return render(
            request,
            "accounts/approval_result.html",
            {"approval": approval, "action": "denied"},
        )


@login_required
def approve_user(request, token):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not allowed to approve users.")
    return _process_approval(request, token, "approve")


@login_required
def deny_user(request, token):
    if not request.user.is_staff:
        return HttpResponseForbidden("You are not allowed to deny users.")
    return _process_approval(request, token, "deny")
