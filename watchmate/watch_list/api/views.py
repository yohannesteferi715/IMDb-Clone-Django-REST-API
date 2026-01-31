from watch_list.api.serializers import WatchListSerializer,StreamPlatformSerializer,ReviewSerializer
from rest_framework import generics,mixins 
from rest_framework.response import Response
from watch_list.models import WatchList,StreamPlatform,Review
from rest_framework import status
from rest_framework.views import APIView
from rest_framework import viewsets
from django.shortcuts import get_object_or_404
from watch_list.api.throtling import ReviewCreateThrottle,ReviewListThrottle
from rest_framework.exceptions  import ValidationError
from rest_framework.permissions import IsAuthenticated,IsAuthenticatedOrReadOnly
from watch_list.api.permissions import  IsAdminOrReadOnly,ReviewUserOrReadOnly
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.throttling import UserRateThrottle,AnonRateThrottle
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters
from .pagination import WatchListPagination,WatchListLOpagnation,WatchListCp
    
class ReviewCreate(generics.CreateAPIView):
    permission_classes=[IsAuthenticated]
    throttle_classes=[ReviewCreateThrottle]
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    def perform_create(self, serializer):
        pk=self.kwargs.get('pk')
        watchlist=WatchList.objects.get(pk=pk)
        review_user=self.request.user
        review_queryset=Review.objects.filter(watchlist=watchlist,review_user=review_user)
        if review_queryset.exists():
            raise ValidationError("you have already reviewed this movie")
        if watchlist.number_rating==0:
            watchlist.avg_rating=serializer.validated_data['rating']
            
        else:
            watchlist.avg_rating = (
        watchlist.avg_rating * watchlist.number_rating +serializer.validated_data['rating']
        ) / (watchlist.number_rating + 1)

        watchlist.number_rating=watchlist.number_rating+1
        watchlist.save()
            
        serializer.save(watchlist=watchlist,review_user=review_user)
    
  
class ReviewList(generics.ListAPIView):
    permission_classes=[IsAuthenticated]
    throttle_classes=[ReviewListThrottle]
    serializer_class=ReviewSerializer
    filter_backends=[DjangoFilterBackend]
    filterset_fields=['review_user__username','active']
    def get_queryset(self):
        pk=self.kwargs['pk']
        
        return Review.objects.filter(watchlist=pk)
       
    
    
class ReviewDetail(generics.RetrieveUpdateDestroyAPIView):
    permission_classes=[ReviewUserOrReadOnly]
    queryset=Review.objects.all()
    serializer_class=ReviewSerializer
    throttle_classes=[ScopedRateThrottle]
    throttle_classes='review-detail'
     
    
    
class MovieListAv(generics.ListCreateAPIView):
    permission_classes=[IsAdminOrReadOnly]
    serializer_class=WatchListSerializer
    queryset=WatchList.objects.all()
    pagination_class=WatchListCp
class MovieDetail(APIView):
    
    permission_classes=[IsAdminOrReadOnly]
    def get(self,request,pk):
       movie=get_object_or_404(WatchList,pk=pk)
       serialized=WatchListSerializer(movie)
       return Response(serialized.data)
    def delete(self,request,pk):
        movie=WatchList.objects.get(pk=pk)
        movie.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    def put(self,request,pk):
        movie=WatchList.objects.get(pk=pk)
        serialized=WatchListSerializer(movie,data=request.data)
        if serialized.is_valid():
            
            serialized.save()
            
            return Response (status=status.HTTP_201_CREATED)
        
        else:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        

class StreamPlatformList(APIView):
    permission_classes=[IsAdminOrReadOnly]
    def get(self,request):
        platform=StreamPlatform.objects.all()
        serialzer=StreamPlatformSerializer(platform,many=True,context={'request': request})
        return Response(serialzer.data)
    def post(self,request):
        serialzer=StreamPlatformSerializer(data=request.data)
        if serialzer.is_valid():
            serialzer.save()
            return Response(serialzer.data)
        else:
            return Response(serialzer.errors)
class SteamPlatformDetailView(APIView):
    permission_classes=[IsAdminOrReadOnly]
    def get(self,request,pk):
        try:
            platfrom=StreamPlatform.objects.get(pk=pk)
            serialized=StreamPlatformSerializer(platfrom,context={'request': request})
            return Response(serialized.data)
        except StreamPlatform.DoesNotExist:
            return Response({"error":"platfrom doesnt exist "},status=status.HTTP_404_NOT_FOUND)
    def put(self,request,pk):
        platfrom=StreamPlatform.objects.get(pk=pk)
        serialized=StreamPlatformSerializer(platfrom,data=request.data)
        if serialized.is_valid():
            serialized.save()
            return Response(status=status.HTTP_201_CREATED)
        else:
            return Response(serialized.errors)

############################## ###########
############################## #########
 