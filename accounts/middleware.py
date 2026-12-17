from django.shortcuts import redirect
from django.conf import settings


class LoginRequiredMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        if not request.user.is_authenticated:

            allowed_urls = [
                settings.LOGIN_URL,
                '/admin/',
            ]

            if request.path not in allowed_urls:
                return redirect(f'{settings.LOGIN_URL}?next={request.path}')

        return self.get_response(request)