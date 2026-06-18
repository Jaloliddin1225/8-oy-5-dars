from django.urls import  path
from .views import CarBrandApiview,CarBrandDetailApiView,CarApiview,CarDetailApiView

urlpatterns = [
    path('brands/',CarBrandApiview.as_view()),
    path('brands/<int:pk>/',CarBrandDetailApiView.as_view()),

    path('cars/',CarApiview.as_view()),
    path('cars/<int:pk>/',CarDetailApiView.as_view()),
    path('cars/brands/<int:brand_id>/',CarApiview.as_view())
]