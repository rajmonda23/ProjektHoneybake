from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="homePage"),
    path("torta/", views.torta, name="tortaPage"),
    path("embelsira/", views.embelsira, name="embelsiraPage"),
    path("biskota/", views.biskota, name="biskotaPage"),
    path("macaroons/", views.macaroons, name="macaroonsPage"),
    path("panetone/", views.panetone, name="panetonePage"),
    path("akullore/", views.akullore, name="akullorePage"),
    path("about/", views.about, name="aboutPage"),
    path("contact/", views.contact, name="contactPage"),
    path("search/", views.search, name="searchPage"),
    path("category/<slug:slug>/", views.category, name="categoryPage"),
    path("order/<int:product_id>/", views.order, name="order"),
    path("product/<int:pk>/", views.product_detail, name="product_detail"),
    path("product/<int:product_id>/review/", views.add_review, name="add_review"),

]