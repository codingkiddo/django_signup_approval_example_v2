from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.urls import reverse


def send_user_approval_email(approval):
    user = approval.user

    base_url = settings.SITE_BASE_URL.rstrip('/')
    approve_path = reverse("accounts:approve_user", args=[approval.token])
    deny_path = reverse("accounts:deny_user", args=[approval.token])

    approve_url = f"{base_url}{approve_path}"
    deny_url = f"{base_url}{deny_path}"

    subject = f"[ACTION REQUIRED] Approve new user: {user.username}"

    text_body = f"""A new user has signed up and requires your approval.

Username: {user.username}
Email: {user.email}

Approve: {approve_url}
Deny: {deny_url}

This is an automated email.
""".strip()

    html_body = f"""
<p>A new user has signed up and requires your approval.</p>

<ul>
  <li><strong>Username:</strong> {user.username}</li>
  <li><strong>Email:</strong> {user.email}</li>
</ul>

<p>
  <a href="{approve_url}"
     style="display:inline-block;padding:10px 16px;margin-right:8px;
            background:#16a34a;color:#ffffff;text-decoration:none;
            border-radius:4px;font-weight:bold;">
    Approve
  </a>

  <a href="{deny_url}"
     style="display:inline-block;padding:10px 16px;
            background:#dc2626;color:#ffffff;text-decoration:none;
            border-radius:4px;font-weight:bold;">
    Deny
  </a>
</p>

<p style="margin-top:16px;font-size:12px;color:#666;">
  If you did not expect this email, you can ignore it.
</p>
""".strip()

    admins = getattr(settings, "ADMINS", [])
    recipients = [email for _, email in admins] or [settings.DEFAULT_FROM_EMAIL]

    msg = EmailMultiAlternatives(
        subject=subject,
        body=text_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=recipients,
    )
    msg.attach_alternative(html_body, "text/html")
    msg.send()
