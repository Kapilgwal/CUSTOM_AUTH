from django.db import models
import hashlib
import uuid 
from django.utils import timezone 
from datetime import timedelta

# User Model
class User(models.Model):
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=100,unique=True)
    password = models.CharField(max_length=100)

    @staticmethod

    def hash_password(raw_password : str) -> str:
        return hashlib.sha256(raw_password.encode()).hexdigest()
    
    def set_password(self,password):
        self.password = self.hash_password(password)
        self.save()
    
    def check_password(self,password : str) -> bool:
        return self.password == self.hash_password(password)
    
    def __str__(self):
        return self.username

#Token Model 
class Token(models.Model):
    key = models.CharField(max_length = 40,unique = True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    @staticmethod
    def generate(user,expiry_minutes = 30):
        token = uuid.uuid4().hex 
        expires_at = timezone.now() + timedelta(minutes = expiry_minutes)
        return Token.objects.create(key = token, user = user, expires_at = expires_at)

    def is_expired(self):
        return timezone.now() > self.expires_at

