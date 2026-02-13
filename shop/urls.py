from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("product/<int:product_id>/", views.product_detail, name="product_detail"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("vendor/", views.vendor_dashboard, name="vendor_dashboard"),
    path("vendor/stores/", views.store_list, name="store_list"),
    path("vendor/stores/create/", views.store_create, name="store_create"),
    path("vendor/stores/<int:store_id>/edit/", views.store_edit, name="store_edit"),
    path(
        "vendor/stores/<int:store_id>/delete/", views.store_delete, name="store_delete"
    ),
    path(
        "vendor/stores/<int:store_id>/products/",
        views.product_list,
        name="product_list",
    ),
    path(
        "vendor/stores/<int:store_id>/products/create/",
        views.product_create,
        name="product_create",
    ),
    path(
        "vendor/stores/<int:store_id>/products/<int:product_id>/edit/",
        views.product_edit,
        name="product_edit",
    ),
    path(
        "vendor/stores/<int:store_id>/products/<int:product_id>/delete/",
        views.product_delete,
        name="product_delete",
    ),
    path("cart/", views.cart_view, name="cart"),
    path("cart/add/<int:product_id>/", views.add_to_cart, name="add_to_cart"),
    path("cart/update/", views.update_cart, name="update_cart"),
    path("checkout/", views.checkout_view, name="checkout"),
    path("reviews/add/<int:product_id>/", views.add_review, name="add_review"),
    path(
        "password-reset/", views.password_reset_request, name="password_reset_request"
    ),
    path(
        "password-reset/<str:uidb64>/<str:token>/",
        views.password_reset_confirm,
        name="password_reset_confirm",
    ),
]
