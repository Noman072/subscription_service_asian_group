from rest_framework import generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .serializers import *

class SubscriptionListCreateView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        # Optimized query to avoid N+1 problems
        return Subscription.objects.filter(user=self.request.user)\
            .select_related('plan')\
            .prefetch_related('plan__features')
    
    def get_serializer_class(self):
        if self.request.method == 'POST':
            return SubscriptionCreateSerializer
        return SubscriptionSerializer

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def change_plan(request, subscription_id):
    subscription = get_object_or_404(
        Subscription.objects.select_related('plan'), 
        id=subscription_id, 
        user=request.user
    )
    
    serializer = PlanChangeSerializer(data=request.data)
    if serializer.is_valid():
        new_plan = get_object_or_404(Plan, id=serializer.validated_data['plan_id'])
        subscription.plan = new_plan
        subscription.save()
        
        # Return updated subscription
        response_serializer = SubscriptionSerializer(subscription)
        return Response(response_serializer.data)
    
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def deactivate_subscription(request, subscription_id):
    subscription = get_object_or_404(
        Subscription, 
        id=subscription_id, 
        user=request.user
    )
    
    subscription.is_active = False
    subscription.save()
    
    return Response({'message': 'Subscription deactivated successfully'})