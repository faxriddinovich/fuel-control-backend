from django.urls import path

from vehicles.views import CarListApiView, CarCreateApiView, CarUpdateApiView, CarDeleteApiView, OrgCarsListApiView

urlpatterns = [
    path('list/<int:pk>/', CarListApiView.as_view()),
    path('create/<int:pk>/', CarCreateApiView.as_view()),
    path('update/<int:pk>/', CarUpdateApiView.as_view()),
    path('delete/<int:pk>/', CarDeleteApiView.as_view()),
    path('org-cars/', OrgCarsListApiView.as_view())
]
