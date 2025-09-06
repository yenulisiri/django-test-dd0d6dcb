from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_model_creation(self):
        calculation = Calculation.objects.create(
            input_1=5,
            input_2=3,
            operation='add',
            result=8  # Expected result for 5 + 3
        )
        self.assertEqual(calculation.input_1, 5)
        self.assertEqual(calculation.input_2, 3)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 8)
        self.assertIsNone(calculation.error)

    def test_model_validation_division_by_zero(self):
        with self.assertRaises(Exception):  # Expect a generic exception due to the attempt to save.  Database will reject the insert.
            Calculation.objects.create(input_1=10, input_2=0, operation='divide')  #Database would throw an exception here as well, because of serializer implementation prevents this.
            

    def test_model_methods_str(self):
        calculation = Calculation.objects.create(
            input_1=5,
            input_2=3,
            operation='add',
            result=8
        )
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")

        calculation_pending = Calculation.objects.create(
            input_1=5,
            input_2=3,
            operation='add'
        )
        self.assertIn("Pending", str(calculation_pending))

        calculation_error = Calculation.objects.create(
            input_1=5,
            input_2=0,
            operation='divide',
            error='division by zero'
        )
        self.assertIn("division by zero", str(calculation_error))