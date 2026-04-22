from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User


@api_view(['POST'])
def api_token_auth(request):
    """
    Custom endpoint to obtain authentication token.
    
    Request body:
    {
        "username": "your_username",
        "password": "your_password"
    }
    
    Response:
    {
        "token": "your_auth_token"
    }
    """
    return obtain_auth_token(request)
