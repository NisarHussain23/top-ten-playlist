from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('topmovies/', include('user_app.api.urls')),
    path('topmovies/', include('playlist_app.urls'))
]
