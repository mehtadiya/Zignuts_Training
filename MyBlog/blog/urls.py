from django.urls import path

from . import views   # views.py from this folder

urlpatterns = [
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("home/", views.home_view, name="home"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile_view, name="profile"),
    path("posts/new/", views.post_create_view, name="post_create"),
    path("posts/<int:post_id>/", views.post_detail_view, name="post_detail"),
    path("posts/<int:post_id>/edit/", views.post_update_view, name="post_update"),
     path("posts/<int:post_id>/delete/", views.post_delete_view, name="post_delete"),
]