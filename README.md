# Django Signup Approval Example

Minimal example: user signs up, admin gets email with Approve / Deny links,
and clicking those links activates or denies the account.

## Quick start

```bash
python -m venv venv
source venv/bin/activate  # on Windows: venv\Scripts\activate

pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then:

1. Visit http://localhost:8000/accounts/signup/
2. Submit the signup form.
3. Check your terminal where `runserver` is running:
   the console email backend will print an email with `Approve` and `Deny` links.
4. Log in to the Django admin at http://localhost:8000/admin/ using the superuser you created.
5. Click the `Approve` link from the console output (you will be redirected to the admin login if not already logged in).
6. After approval, the user will have `is_active=True` and can log in normally.

## Notes

- Email is sent to `ADMINS` using the console backend by default.
- Update `SITE_BASE_URL` in `signup_approval/settings.py` if you expose this over a different host/port.
- For real email sending, configure `EMAIL_BACKEND` and SMTP settings in `settings.py`.
```
