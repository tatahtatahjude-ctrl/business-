from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("account/register/", views.register, name="register"),
    path("account/login/", views.login_view, name="login"),
    path("account/logout/", views.logout_view, name="logout"),
    path("account/", views.account, name="account"),
    path("account/<str:section>/", views.dashboard, name="dashboard"),
    path("orders/clear/", views.clear_orders, name="clear_orders"),
    path("orders/<slug:slug>/", views.create_order, name="create_order"),
]
