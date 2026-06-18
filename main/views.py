from django.shortcuts import render
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from .models import Car,CarBrand
from .serializers import CarSerializer,CarBrandSerializer
# Create your views here.

class CarBrandApiview(ListCreateAPIView):
    queryset =CarBrand.objects.all()
    serializer_class = CarBrandSerializer
class CarBrandDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = CarBrand.objects.all()
    serializer_class = CarBrandSerializer


class CarApiview(ListCreateAPIView):
    serializer_class = CarSerializer

    def get_queryset(self):
        brand_id =self.kwargs.get('brand_id')
        if brand_id:
            return Car.objects.filter(brand_id = brand_id)
        return Car.objects.all()


class CarDetailApiView(RetrieveUpdateDestroyAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer


