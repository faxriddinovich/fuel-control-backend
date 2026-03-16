from django.contrib.auth import authenticate, login, logout
from django.db.models import Q
from rest_framework.exceptions import PermissionDenied
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.generics import DestroyAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView

from accounts.models import User
from accounts.permissions import IsAdminOrSuperAdmin
from accounts.serializers import UserListSerializer, UserCreateSerializer, UserDetailSerializer, UserUpdateSerializer
from organizations.models import Organization


class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if not user:
            return Response(
                {"error": "Invalid credentials"},
                status=400
            )

        login(request, user)

        return Response({
            "id": user.id,
            "username": user.username,
            "role": user.role
        })


class LogoutAPIView(APIView):

    def post(self, request):
        logout(request)

        return Response({"message": "Logged out"})


class MeAPIView(APIView):

    def get(self, request):
        user = request.user

        organization = None
        if user.role == "ADMIN":
            org = Organization.objects.filter(admin=user).first()
            if org:
                organization = {
                    "id": org.id,
                    "name": org.name
                }
        else:
            if user.org:
                organization = {
                    "id": user.org.id,
                    "name": user.org.name
                }

        return Response({
            "id": user.id,
            "username": user.username,
            "role": user.role,
            "organization": organization
        })


class UsersListAPIView(APIView):
    permission_classes = [IsAdminOrSuperAdmin]

    def get(self, request):
        user = request.user

        search = request.query_params.get("search")

        role = request.query_params.get("role")

        queryset = User.objects.filter(
            is_deleted=False
        ).exclude(id=self.request.user.id)

        if user.role == "ADMIN":
            organization = Organization.objects.filter(admin=user).first()
            queryset = queryset.filter(org=organization)
        if search:
            queryset = queryset.filter(
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search)
            )

        if role:
            queryset = queryset.filter(role=role)

        serializer = UserListSerializer(queryset, many=True)
        return Response(serializer.data)


class UserDetailAPIView(RetrieveAPIView):
    serializer_class = UserDetailSerializer
    permission_classes = [IsAdminOrSuperAdmin]

    def get_queryset(self):
        user = self.request.user

        if user.role == "SUPER_ADMIN":
            return User.objects.select_related("org")
        elif user.role == "ADMIN":
            organization = Organization.objects.filter(admin=user).first()
            return User.objects.select_related("org").filter(org=organization).exclude(is_deleted=True)
        return User.objects.select_related("org").filter(
            organization=user.organization
        )


class CreateUserAPIView(CreateAPIView):
    serializer_class = UserCreateSerializer
    permission_classes = [IsAdminOrSuperAdmin]

    def perform_create(self, serializer):
        request_user = self.request.user
        role = serializer.validated_data.get("role")

        if role == "SUPER_ADMIN":
            raise PermissionDenied("Super Admin cannot be created.")
        if request_user.role == "ADMIN":
            serializer.save(org=request_user.organization)
        else:
            serializer.save()


class UpdateUserAPIView(UpdateAPIView):
    serializer_class = UserUpdateSerializer
    queryset = User.objects.all()
    permission_classes = [IsAdminOrSuperAdmin]


class UserDeleteAPIView(DestroyAPIView):
    queryset = User.objects.all()
    permission_classes = [IsAdminOrSuperAdmin]
