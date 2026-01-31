from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from rest_framework.authtoken.models import  Token
class Register(APITestCase):
    def test_register(self):
        data={
            "username":"yonas",
            "email":"yrt4@gami.com",
            "password":"1234",
            "password2":"1234"
        }
        response=self.client.post(reverse('register'),data)
        self.assertEqual(response.status_code,status.HTTP_201_CREATED)
        
class LoginLogout(APITestCase):
    def setUp(self):
        self.user=User.objects.create_user(username='yoni1324',email="rt@g.com",password="123421")
       
    def test_login(self):
        data={
            "username":'yoni1324',
            "password":"123421"
        }
        response=self.client.post(reverse("login"),data)
        self.assertEqual(response.status_code,status.HTTP_200_OK)
    def test_logout(self):
        self.token=Token.objects.get(user__username='yoni1324')    
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        response=self.client.post(reverse("logout"))
        self.assertEqual(response.status_code,status.HTTP_200_OK)
        

