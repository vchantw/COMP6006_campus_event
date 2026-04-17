from django.contrib import admin
from events_app.views import error_404, error_500
from django.urls import path, include
from django.urls import re_path
from django.views.static import serve
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('events_app.urls')),
]

handler404 = error_404
handler500 = error_500

if settings.DEBUG is False:
    urlpatterns += [re_path(r'^static/(?P<path>.*)$', serve,{'document_root': settings.STATIC_ROOT})]
