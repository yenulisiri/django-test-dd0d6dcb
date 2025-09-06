from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        
    def test_serializer_valid_data(self):
        data = {
            'input_1': 5,
            'input_2': 3,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_serializer_invalid_data_division_by_zero(self):
        data = {
            'input_1': 10,
            'input_2': 0,
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Division by zero is not allowed.", serializer.errors['non_field_errors'])

    def test_serializer_invalid_data_missing_fields(self):
        data = {
            'input_1': 5,
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn("Both input_1 and input_2 are required.", serializer.errors['non_field_errors'])