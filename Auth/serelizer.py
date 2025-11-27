from rest_framework import serializers
from Auth.models import User
class UserSerializer(serializers.ModelSerialize):
    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'password']