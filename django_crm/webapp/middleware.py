from threading import local
from django.utils.deprecation import MiddlewareMixin

_user_state = local()

def get_current_user():
    """Return the current user stored by the middleware or None."""
    return getattr(_user_state, 'user', None)


class CurrentUserMiddleware(MiddlewareMixin):
    """Middleware that saves the current request user in a thread-local.

    Usage: add 'webapp.middleware.CurrentUserMiddleware' to `MIDDLEWARE`.
    """

    def process_request(self, request):
        _user_state.user = getattr(request, 'user', None)

    def process_response(self, request, response):
        try:
            del _user_state.user
        except AttributeError:
            pass
        return response
