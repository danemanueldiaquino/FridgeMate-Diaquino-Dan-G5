
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView
from django.contrib.staticfiles.views import serve as serve_static

urlpatterns = [
    # Redirect root URL to /login/
    path('', RedirectView.as_view(url='login/', permanent=False)),

    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
]

# Serve static files locally when DEBUG=False.
# Do not use this insecure option in production.
if not settings.DEBUG:
    urlpatterns += [
        path(
            'static/<path:path>',
            serve_static,
            {'insecure': True},
        ),
    ]

# Serve uploaded media files during local development.
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )

handler404 = 'accounts.views.custom_404'
handler500 = 'accounts.views.custom_500'
