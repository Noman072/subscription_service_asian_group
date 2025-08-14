from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework import status
from .models import Feature, Plan, Subscription

class SubscriptionAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.client.force_authenticate(user=self.user)
        
        # Create test data
        self.feature1 = Feature.objects.create(name='Feature 1')
        self.feature2 = Feature.objects.create(name='Feature 2')
        
        self.plan1 = Plan.objects.create(name='Basic Plan')
        self.plan1.features.add(self.feature1)
        
        self.plan2 = Plan.objects.create(name='Pro Plan')
        self.plan2.features.add(self.feature1, self.feature2)
    
    def test_create_subscription(self):
        data = {'plan': self.plan1.id}
        response = self.client.post('/api/subscriptions/', data)
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Subscription.objects.filter(user=self.user, plan=self.plan1).exists())
    
    def test_list_subscriptions_with_nested_data(self):
        Subscription.objects.create(user=self.user, plan=self.plan1)
        
        response = self.client.get('/api/subscriptions/')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        
        subscription_data = response.data[0]
        self.assertIn('plan', subscription_data)
        self.assertIn('features', subscription_data['plan'])
        self.assertEqual(len(subscription_data['plan']['features']), 1)
    
    def test_change_plan(self):
        subscription = Subscription.objects.create(user=self.user, plan=self.plan1)
        
        data = {'plan_id': self.plan2.id}
        response = self.client.patch(f'/api/subscriptions/{subscription.id}/change-plan/', data)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        subscription.refresh_from_db()
        self.assertEqual(subscription.plan, self.plan2)
    
    def test_query_optimization(self):
        # Create different users to avoid unique constraint issues
        user2 = User.objects.create_user(username='user2', password='pass')
        user3 = User.objects.create_user(username='user3', password='pass')
        
        # Create subscriptions for different users
        Subscription.objects.create(user=self.user, plan=self.plan1)
        Subscription.objects.create(user=user2, plan=self.plan2)
        Subscription.objects.create(user=user3, plan=self.plan1)
        
        # Test query optimization for current user only
        with self.assertNumQueries(3):  # 1 for subscriptions, 1 for plans, 1 for features
            response = self.client.get('/api/subscriptions/')
            # Access nested data to trigger queries if not optimized
            for sub in response.data:
                _ = sub['plan']['features']
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)  # Only current user's subscription