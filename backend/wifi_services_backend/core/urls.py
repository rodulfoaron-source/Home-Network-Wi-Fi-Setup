from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from wifi_services.views import ServiceListView, ServiceDetailView, UserListView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Service Endpoints
    path('api/services/', ServiceListView.as_view(), name='services'),
    path('api/services/<int:pk>/', ServiceDetailView.as_view(), name='service-detail'),
    
    # User Endpoints
    path('api/users/', UserListView.as_view(), name='users'),
    
    # Authentication (JWT)
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)