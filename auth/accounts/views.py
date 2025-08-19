# import from rest_framework
from rest_framework.permissions import AllowAny
from rest_framework import generics,status
from rest_framework.views import APIView
from rest_framework.response import Response

# import from native files 
from .models import User,Token 
from .serializers import UserSerializer,RegistrationSerializer,LoginSerializer

def get_user_from_token(request):
    auth_header = request.headers.get("Authorization")

    if not auth_header or not auth_header.startswith("Token "):  
        return None 

    key = auth_header.split(" ")[1]

    try:
        token = Token.objects.get(key = key)
        if token.is_expired():
            token.delete()
            return None 
        return token.user 
    
    except Token.DoesNotExist:
        return None 



class registerView(generics.CreateAPIView):
    serializer_class = RegistrationSerializer
    permission_classes = [AllowAny]

class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self,request):
        serializer = LoginSerializer(data = request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        password = serializer.validated_data["password"]

        try:
            user = User.objects.get(email = email)
        except User.DoesNotExist:
            return Response({"Invalid credentials"},status = status.HTTP_400_BAD_REQUEST)

        if not user.check_password(password = password):
            return Response({"Invalid credentials"},status = status.HTTP_400_BAD_REQUEST)

        token = Token.generate(user)
        return Response({"user" : UserSerializer(user).data, "token" : token.key,"expires_at" : token.expires_at},status=status.HTTP_200_OK)
    
class MeView(APIView):
    def get(self,request):
        user = get_user_from_token(request)

        if not user:
            return Response({"Not authenticated"})
        return Response(UserSerializer(user).data)
    
class LogoutView(APIView):
    def post(self,request):
        auth_header = request.header.get("Authorization")

        if not auth_header or not auth_header.startswith("Token "):
            return Response({"Token Required"})
        
        key = auth_header.split(" ")
        Token.objects.filter(key = key[1]).delete()
        return Response({"Logged out"},status=status.HTTP_200_OK)
    




