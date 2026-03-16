from rest_framework.generics import ListAPIView, CreateAPIView, DestroyAPIView, UpdateAPIView, RetrieveAPIView

from .models import Organization
from .permissions import IsSuperAdmin
from .serializers import OrganizationListSerializer, OrganizationCreateSerializer, OrganizationUpdateSerializer, \
    OrganizationDetailSerializer


class OrganizationListAPIView(ListAPIView):
    serializer_class = OrganizationListSerializer
    permission_classes = [IsSuperAdmin]

    def get_queryset(self):
        queryset = Organization.objects.filter(is_deleted=False).select_related("admin")

        search = self.request.query_params.get("search")
        if search:
            queryset = queryset.filter(name__icontains=search)

        return queryset


class OrganizationDetailAPIView(RetrieveAPIView):
    serializer_class = OrganizationDetailSerializer
    permission_classes = [IsSuperAdmin]

    def get_queryset(self):
        return Organization.objects.filter(is_deleted=False)


class OrganizationCreateAPIView(CreateAPIView):
    serializer_class = OrganizationCreateSerializer
    permission_classes = [IsSuperAdmin]


class OrganizationUpdateAPIView(UpdateAPIView):
    serializer_class = OrganizationUpdateSerializer
    permission_classes = [IsSuperAdmin]

    def get_queryset(self):
        return Organization.objects.filter(is_deleted=False)


class OrganizationDeleteAPIView(DestroyAPIView):
    permission_classes = [IsSuperAdmin]

    def get_queryset(self):
        return Organization.objects.filter(is_deleted=False)

    def perform_destroy(self, instance):
        instance.is_deleted = True
        instance.save()
