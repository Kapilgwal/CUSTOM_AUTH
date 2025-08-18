from .models import User,Token
from rest_framework import serializers

class UserSerializer(serializers.Serializer):
    class Meta:
        model = User 
        fields = ['id','username','email']

class RegistrationSerializer(serializers.Serializer):
    class Meta:
        model = User
        fields = ['email','username','password']

    def create(self,validate_data):
        user = User(
            email = validate_data["email"],
            password = validate_data["password"],
        )

        user.set_password(validate_data["password"])
        user.save()
        return User


    
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only = True)