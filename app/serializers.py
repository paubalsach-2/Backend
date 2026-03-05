from rest_framework import serializers
from .models import Recurs

class RecursSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recurs
        fields = '__all__'
