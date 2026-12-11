from django.urls import path
from . import views
urlpatterns=[
 path("",views.home,name="home"),path("signup/",views.signup,name="signup"),path("signin/",views.signin,name="signin"),path("signout/",views.signout,name="signout"),
 path("profile/",views.profile,name="profile"),path("category/<slug:slug>/",views.category,name="category"),path("product/<slug:slug>/",views.product_detail,name="product_detail"),
 path("cart/",views.cart,name="cart"),path("cart/add/<int:product_id>/",views.add_to_cart,name="add_to_cart"),path("cart/update/<int:product_id>/",views.update_cart,name="update_cart"),path("cart/remove/<int:product_id>/",views.remove_from_cart,name="remove_from_cart"),
 path("wishlist/",views.wishlist,name="wishlist"),path("wishlist/toggle/<int:product_id>/",views.wishlist_toggle,name="wishlist_toggle"),
 path("checkout/",views.checkout,name="checkout"),path("payment/mock/<int:order_id>/",views.mock_payment,name="mock_payment"),path("payment/mock/<int:order_id>/result/",views.mock_payment_result,name="mock_payment_result"),path("payment/verify/<int:order_id>/",views.payment_verify,name="payment_verify"),
 path("orders/",views.order_history,name="order_history"),path("orders/<int:order_id>/",views.order_detail,name="order_detail"),path("orders/<int:order_id>/cancel/",views.cancel_order,name="cancel_order"),
 path("staff/dashboard/",views.dashboard,name="dashboard"),
]
