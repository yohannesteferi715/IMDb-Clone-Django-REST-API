from django_filters.rest_framework import FilterSet
from watch_list.models import WatchList,Review,StreamPlatform
class WatchListFilter(FilterSet):
    class Meta:
        model=StreamPlatform
        fields={
            'watchlist__title':['exact']
            
        }
        






