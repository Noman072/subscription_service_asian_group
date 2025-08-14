from django.contrib import admin
from django.urls import path
from app import views  # Direct import from app

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Subscription API endpoints - directly defined here
    path('api/subscriptions/', views.SubscriptionListCreateView.as_view(), name='subscription-list-create'),
    path('api/subscriptions/<int:subscription_id>/change-plan/', views.change_plan, name='change-plan'),
    path('api/subscriptions/<int:subscription_id>/deactivate/', views.deactivate_subscription, name='deactivate-subscription'),
]