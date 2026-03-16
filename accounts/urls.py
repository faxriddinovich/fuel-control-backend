from django.urls import path
from .views import LoginAPIView, LogoutAPIView, MeAPIView, UsersListAPIView, UserDeleteAPIView, CreateUserAPIView, \
    UserDetailAPIView, UpdateUserAPIView

urlpatterns = [
    path("login/", LoginAPIView.as_view()),
    path("logout/", LogoutAPIView.as_view()),
    path("me/", MeAPIView.as_view()),
    path("list/", UsersListAPIView.as_view()),
    path('detail/<int:pk>/', UserDetailAPIView.as_view()),
    path('delete/<int:pk>/', UserDeleteAPIView.as_view()),
    path('create/', CreateUserAPIView.as_view()),
    path('update/<int:pk>/', UpdateUserAPIView.as_view()),
]
