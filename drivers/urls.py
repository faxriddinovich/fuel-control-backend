from django.urls import path

from drivers.views import DriverListAPIView, DriverCreateOrUpdateAPIView

urlpatterns = [
    path('list/', DriverListAPIView.as_view()),
    path('set-license/', DriverCreateOrUpdateAPIView.as_view()),

]
