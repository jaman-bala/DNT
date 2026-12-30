from config.utils import env

_smtp_backend = "django.core.mail.backends.smtp.EmailBackend"
_default_mailer = {
    "BACKEND": env(
        "EMAIL_BACKEND", default="django.core.mail.backends.console.EmailBackend"
    ),
}
if _default_mailer["BACKEND"] == _smtp_backend:
    _default_mailer["OPTIONS"] = {
        "host": env("EMAIL_HOST", default="localhost"),
        "port": int(env("EMAIL_PORT", default=587)),
        "username": env("EMAIL_HOST_USER", default=""),
        "password": env("EMAIL_HOST_PASSWORD", default=""),
        "use_tls": env("EMAIL_USE_TLS", default=True, is_bool=True),
    }
MAILERS = {"default": _default_mailer}

DEFAULT_FROM_EMAIL = env("DEFAULT_FROM_EMAIL", default="noreply@example.com")

# Base URL of the frontend app that hosts the reset-password / verify-email
# pages linked to from emails (this API never renders those pages itself).
FRONTEND_URL = env("FRONTEND_URL", default="http://localhost:3000")

# If True, AuthService.login rejects users who have an email on file that
# isn't verified yet. Off by default so the template works out of the box
# without forcing an email step.
REQUIRE_EMAIL_VERIFICATION = env(
    "REQUIRE_EMAIL_VERIFICATION", default=False, is_bool=True
)
