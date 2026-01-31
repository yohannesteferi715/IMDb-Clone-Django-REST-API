from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token
from watch_list.api import serializers
from watch_list import models 


class StreamPlatform(APITestCase):
    def setUp(self):
        self.user=User.objects.create_user(username='yoniyo',password='1234',email='gt@gmail.com')
        self.token=Token.objects.get(user__username=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        self.stream=models.StreamPlatform.objects.create(name='netflix',about='#2 platform' ,website='https://www.primevideos.com/et/')
    def test_streamplatform_create(self):
        data={
            "name":"netflix",
            "about":"#1 streaming platform",
            "website":"https://www.netflix.com/et/"
            
            
        }
        response=self.client.post(reverse('platform_list'),data)
        self.assertEqual(response.status_code,status.HTTP_403_FORBIDDEN)
    def test_streamplatform_list(self):
        response=self.client.get(reverse('platform_list'))
        self.assertEqual(response.status_code,status.HTTP_200_OK)
    