"""
URL configuration for django_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,  # POST -> {"username", "password"} => returns {"access", "refresh"}
    TokenRefreshView,  # POST -> {"refresh"} => {"access"}
    TokenVerifyView,  # POST -> {"token"} => 200 if valid
)
from posts.views import JWTLogoutView

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)  # import SpectacularAPIView, Redoc View and Swagger View

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include("posts.urls")),
    path(
        "api-auth/", include("rest_framework.urls")
    ),  # For monolithic log in logic (Browsable API login - SessionAuth - still available)
    # JWT logic
    path("api/v1/auth/token/", TokenObtainPairView.as_view(), name="jwt_obtain"),
    path("api/v1/auth/token/refresh/", TokenRefreshView.as_view(), name="jwt_refresh"),
    path("api/v1/auth/token/verify/", TokenVerifyView.as_view(), name="jwt_verify"),
    path("api/v1/auth/logout/", JWTLogoutView.as_view(), name="jwt_logout"),
    # # Default rest token based auth
    # path(
    #     "api/v1/dj-rest-auth/", include("dj_rest_auth.urls")
    # ),  # For Login/logut/password rest endpoints logic
    # path(
    #     "api/v1/dj-rest-auth/registration/", include("dj_rest_auth.registration.urls")
    # ),  # User registration/signup endpoint
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),  # Schema file url
    path(
        "api/schema/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),  # Redoc documentation url
    path(
        "api/schema/swagger-ui/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),  # SwaggerUI documentatio  url
]
