from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input_1', 'input_2', 'operation', 'result', 'error', 'timestamp']
        read_only_fields = ['id', 'result', 'error', 'timestamp']

    def validate(self, data):
        """
        Check that input_1 and input_2 are valid numbers, and that division by zero is prevented.
        """
        try:
            input_1 = data['input_1']
            input_2 = data['input_2']
        except KeyError:
            raise serializers.ValidationError("Both input_1 and input_2 are required.")

        if data['operation'] == 'divide' and input_2 == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")

        return data

    def create(self, validated_data):
        input_1 = validated_data['input_1']
        input_2 = validated_data['input_2']
        operation = validated_data['operation']
        result = None
        error = None

        try:
            if operation == 'add':
                result = input_1 + input_2
            elif operation == 'subtract':
                result = input_1 - input_2
            elif operation == 'multiply':
                result = input_1 * input_2
            elif operation == 'divide':
                result = input_1 / input_2
        except Exception as e:
            error = str(e)

        validated_data['result'] = result
        validated_data['error'] = error

        return Calculation.objects.create(**validated_data)