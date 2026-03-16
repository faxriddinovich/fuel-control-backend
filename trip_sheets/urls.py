from django.urls import path

from trip_sheets.views import TripSheetListApiView, TripSheetCreateApiView, TripSheetCloseApiView

urlpatterns = [
    path('list/', TripSheetListApiView.as_view()),
    path('create/', TripSheetCreateApiView.as_view()),
    path('close/<int:pk>/', TripSheetCloseApiView.as_view()),
]
