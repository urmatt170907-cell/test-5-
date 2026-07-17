from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView
)
from drf_spectacular.utils import extend_schema


urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/v1/', include('blog.urls')),

    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),

    path(
    'api/schema/',
    SpectacularAPIView.as_view(
        authentication_classes=[]
    ),
    name='schema'
),

    path(
        'api/docs/',
        SpectacularSwaggerView.as_view(
            url_name='schema'
        )
    ),
]