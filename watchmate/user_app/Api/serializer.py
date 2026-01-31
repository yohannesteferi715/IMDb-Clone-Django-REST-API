from django.contrib.auth.models import User
from rest_framework import serializers


class RegistrationSerializer(serializers.ModelSerializer):
    password2=serializers.CharField(style={'input_type':'passowrd'},write_only=True)
    
    class Meta:
        model=User
        fields=['email','username','password','password2']
        extra_kwargs={
            "password":{'write_only':True}
        }
    def save(self):
        password=self.validated_data['password']
        password2=self.validated_data['password2']
        if password!=password2:
            raise serializers.ValidationError('password must match')
        email=self.validated_data['email']
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError('email already used ')
        account=User(email=email,username=self.validated_data['username'])
        account.set_password(password)
        account.save()
        return account
     ###################3
    def create(self, validated_data):
        validated_data['mysecondname']='yonione '
        return User.objects.create_user(**validated_data)