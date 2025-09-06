from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)  # Authenticate the client

    def test_get_endpoint(self):
        Calculation.objects.create(input_1=5, input_2=3, operation='add', result=8)
        url = reverse('calculation-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['input_1'], '5.0000000000')  # Serialized as string


    def test_post_endpoint_valid(self):
        url = reverse('calculation-list')
        data = {
            'input_1': 5,
            'input_2': 3,
            'operation': 'add'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_post_endpoint_invalid_division_by_zero(self):
        url = reverse('calculation-list')
        data = {
            'input_1': 10,
            'input_2': 0,
            'operation': 'divide'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Division by zero is not allowed.", response.data['non_field_errors'])
        self.assertEqual(Calculation.objects.count(), 0)

    def test_get_detail_endpoint(self):
        calculation = Calculation.objects.create(input_1=5, input_2=3, operation='add', result=8)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input_1'], '5.0000000000')

    def test_put_detail_endpoint(self):
        calculation = Calculation.objects.create(input_1=5, input_2=3, operation='add', result=8)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {'input_1': 10, 'input_2': 2, 'operation': 'multiply'}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        calculation.refresh_from_db()
        self.assertEqual(calculation.input_1, 10)
        self.assertEqual(calculation.operation, 'multiply')
        self.assertEqual(calculation.result, 20)

    def test_delete_detail_endpoint(self):
        calculation = Calculation.objects.create(input_1=5, input_2=3, operation='add', result=8)
        url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_get_detail_endpoint_not_found(self):
        url = reverse('calculation-detail', kwargs={'pk': 999}) # Non existent id
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)