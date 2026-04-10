

from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,TokenVerifyView,TokenRefreshView,TokenBlacklistView
)
urlpatterns = [
    path("admin/", admin.site.urls),
    path("query/", include("query.urls")),
    path("api-auth/", include("rest_framework.urls")),
    
    # schema endpoint (VERY IMPORTANT)
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),

    # swagger docs
    path('', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]
