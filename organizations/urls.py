from django.urls import path

from .views import *

urlpatterns = [
    path("list/", OrganizationListAPIView.as_view()),
    path("create/", OrganizationCreateAPIView.as_view()),
    path("detail/<int:pk>/", OrganizationDetailAPIView.as_view()),
    path("update/<int:pk>/", OrganizationUpdateAPIView.as_view()),
    path("delete/<int:pk>/", OrganizationDeleteAPIView.as_view()),
]
