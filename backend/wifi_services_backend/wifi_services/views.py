from rest_framework import generics, permissions
from django.contrib.auth.models import User
from wifi_services.models import Service
from wifi_services.serializers import ServiceSerializer, UserSerializer

# ... rest of your view code

# Custom permission to check if a user is a superuser
class IsSuperUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_superuser)

# 1. ListView: Publicly accessible Home Screen
class ServiceListView(generics.ListAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]

# 2. DetailView: Only accessible if Authenticated
class ServiceDetailView(generics.RetrieveAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.IsAuthenticated]

# 3. UserListView: Only accessible by Superusers + Authenticated
class UserListView(generics.ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated, IsSuperUser]