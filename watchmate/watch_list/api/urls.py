from django.urls import path,include
from rest_framework.routers import DefaultRouter
from watch_list.api.views import (MovieListAv,MovieDetail,
                                  StreamPlatformList,
                                  SteamPlatformDetailView,ReviewList,ReviewDetail,
                                  ReviewCreate,WatchList)

urlpatterns = [
    path('list/', MovieListAv.as_view(), name='movie-list'),
   path('<int:pk>',MovieDetail.as_view(),name='movie-detail'),
   path('stream',StreamPlatformList.as_view(),name='platform_list'),
   path('stream/<int:pk>',SteamPlatformDetailView.as_view(),name='platform_view'),
   path('<int:pk>/reviews/',ReviewList.as_view(),name='review_list'),
   path('review/<int:pk>',ReviewDetail.as_view(),name='review-detail'),
   path('<int:pk>/review-create',ReviewCreate.as_view(),name='review-create'),
  
   
   
]
