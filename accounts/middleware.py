from .models import RevokedToken
from rest_framework_simplejwt.tokens import AccessToken
from rest_framework_simplejwt.exceptions import InvalidToken
from django.http import JsonResponse

class RevokedTokenMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        auth_header = request.headers.get('Authorization')
        if auth_header and auth_header.startswith('Bearer '):
            token_str = auth_header.split(' ')[1]
            try:
                access_token = AccessToken(token_str)
                # Verifica se o token original (refresh) foi revogado? 
                # Na prática, para logout, invalidamos o refresh.
                # Mas para acesso, podemos verificar se o jti do access está na blacklist? 
                # O ideal seria invalidar o refresh e, quando o access expirar, não conseguir novo.
                # Vamos simplificar: na validação do access, não faremos verificação extra.
                # O logout apenas impede a renovação do refresh.
                pass
            except InvalidToken:
                pass
        return self.get_response(request)