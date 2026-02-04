from django.conf import settings
from django.core.handlers import asgi
from django.http import HttpRequest, JsonResponse
from django.urls import path

if not settings.configured:
    settings.configure(
        ROOT_URLCONF=__name__,
        DEBUG=True,
        ALLOWED_HOSTS=["*"],
    )


def hello_world(request: HttpRequest) -> JsonResponse:
    name: str = request.GET.get("name", "World")
    return JsonResponse(
        {
            "message": f"Hello, {name}!",
            "source": "Django-Hello-World",
        }
    )


urlpatterns = [
    path("", hello_world),
]
app = asgi.ASGIHandler()
