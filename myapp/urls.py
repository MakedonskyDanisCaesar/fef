from django.urls import path
from .views import ProductListView, ProductCreateView
from .views_auth import UserLoginView, UserLogoutView, UserRegisterView, profile_view

urlpatterns = [
    path("", ProductListView.as_view(), name="index"),
    path("create/", ProductCreateView.as_view(), name="create_product"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("register/", UserRegisterView.as_view(), name="register"),
    path("profile/", profile_view, name="profile"),
    path("logout_done/", UserLogoutView.as_view(), name="logout_done"),
]
