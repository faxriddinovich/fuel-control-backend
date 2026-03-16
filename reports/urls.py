from django.urls import path

from reports.views import DashboardStatsApiView

urlpatterns = [path('get/', DashboardStatsApiView.as_view())]
