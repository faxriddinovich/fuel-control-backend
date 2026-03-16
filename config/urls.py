from django.urls import path, include

urlpatterns = [
    path('api/v1/user/', include('accounts.urls')),
    path('api/v1/organization/', include('organizations.urls')),
    path('api/v1/driver/', include('drivers.urls')),
    path('api/v1/car/', include('vehicles.urls')),
    path('api/v1/trip-sheet/', include('trip_sheets.urls')),
    path('api/v1/fuel/', include('fuel.urls')),
    path('api/v1/reports/', include('reports.urls')),
]
