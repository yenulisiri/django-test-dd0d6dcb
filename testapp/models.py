from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    input_1 = models.DecimalField(max_digits=20, decimal_places=10)
    input_2 = models.DecimalField(max_digits=20, decimal_places=10)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ])
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    error = models.CharField(max_length=255, blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.input_1} {self.operation} {self.input_2} = {self.result or self.error or 'Pending'}"