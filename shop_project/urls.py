from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
urlpatterns=[
 path("admin/",admin.site.urls),
 path("accounts/password_change/",auth_views.PasswordChangeView.as_view(template_name="store/password_change.html",success_url="/profile/"),name="password_change"),
 path("",include("store.urls")),
]
