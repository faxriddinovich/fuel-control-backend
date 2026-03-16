from django.urls import path

from fuel.views import FuelRequestCreateApiView, FuelRequestApproveApiView, FuelRequestListApiView, FuelLogListApiView

urlpatterns = [
    path('request/list/', FuelRequestListApiView.as_view()),
    path('request/create/', FuelRequestCreateApiView.as_view()),
    path('request/approve/<int:pk>/', FuelRequestApproveApiView.as_view()),
    path('log/', FuelLogListApiView.as_view())
]
