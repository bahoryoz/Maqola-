"""
Loyiha darajasidagi URL'lar.

Bu fayl tayyor. Ilova (blog) ichidagi barcha manzillar blog/urls.py orqali
shu yerga ulanadi (include).
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),
]
