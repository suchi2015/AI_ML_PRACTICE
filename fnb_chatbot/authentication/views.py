import bcrypt
from django.db import connection
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken


@api_view(['POST'])
def login_user(request):

    phone = request.data.get("phone")
    password = request.data.get("password")

    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT user_id, password FROM users WHERE phone=%s",
            [phone]
        )
        user = cursor.fetchone()

    if not user:
        return Response({"error": "User not found"}, status=404)

    user_id, hashed_password = user

    if not bcrypt.checkpw(password.encode(), hashed_password.encode()):
        return Response({"error": "Invalid password"}, status=401)

    refresh = RefreshToken()
    refresh["user_id"] = user_id

    return Response({
        "access_token": str(refresh.access_token),
        "refresh_token": str(refresh)
    })


@api_view(['POST'])
def logout_user(request):

    refresh_token = request.data.get("refresh_token")

    token = RefreshToken(refresh_token)
    token.blacklist()

    return Response({"message": "Logged out successfully"})