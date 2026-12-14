from rest_framework_simplejwt.tokens import RefreshToken


def generate_tokens(user):
    if not user.is_active:
        raise ValueError("Inactive user")

    refresh = RefreshToken.for_user(user)

    return {
        "refresh": str(refresh),
        "access": str(refresh.access_token)
    }