from rest_framework.decorators import api_view ,permission_classes, action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response 
from . import tmdb
from rest_framework import status,viewsets
from rest_framework.permissions import IsAuthenticated
from .models import MovieEntry, SongEntry
from .serializers import MovieEntrySerializer, SongEntrySerializer
from django.db import transaction


@api_view(['GET'])
@permission_classes([AllowAny])
def tmdb_search(request):
    query = request.query_params.get("query")
    if not query:
        return Response({"detial":"Enter valid input or Name "}, status=status.HTTP_400_BAD_REQUEST)

    page = int(request.query_params.get("page",1))
    
    try:
        search_data = tmdb.search_movies(query, page=page)
    except Exception as e:
        print("tmdb Error:",e)
        return Response({"error":"TMDB Services error or Request timeout"} ,status=status.HTTP_502_BAD_GATEWAY)
    
    results =[]
    for n in search_data.get("results",[]):
        results.append({
                "tmdb_id": n.get("id"),
                "title": n.get("title") or n.get("name"),
                "description" :n.get("overview"),
                "poster_path": n.get("poster_path"),
                "release_date": n.get("release_date")
            } )
    return Response({"page": search_data.get("page"), "results":results})   

class MovieEntryView(viewsets.ModelViewSet):
    serializer_class =MovieEntrySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return MovieEntry.objects.filter(user=self.request.user).order_by('position')
    
    def perform_create(self, serializer):
        serializer.save()

    @action(detail=False, methods=['POST'], url_path='reorder')
    def reorder(self, request):
        order = request.data.get("order") 
        if not isinstance(order, list):
            return Response({"detail":"order must be a list of entry ID."},status=status.HTTP_400_BAD_REQUEST)
        
        queryset = self.get_queryset()
        current_ids = list(queryset.values_list('id', flat=True))
        
        #check validity
        if set(order) != set(current_ids) or len(order) != len(current_ids):
            return Response({"delail":" order must include all your entry ID "}, status=status.HTTP_400_BAD_REQUEST)
        
        with transaction.atomic():
            for idx, entry_id in enumerate(order, start=1):
                MovieEntry.objects.filter(id=entry_id, user=request.user).update(position=idx)
        
        return Response ({"detail":"Reorder Successfully."},status=status.HTTP_200_OK)
     

class SongEntryView(viewsets.ModelViewSet):
    serializer_class =SongEntrySerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return SongEntry.objects.filter(user=self.request.user).order_by('position')
    
    def perform_create(self, serializer):
        serializer.save()

    @action(detail=False, methods=['POST'], url_path='reorder')
    def reorder(self, request):
        order = request.data.get("order") 
        if not isinstance(order, list):
            return Response({"detail":"order must be a list of entry ID."},status=status.HTTP_400_BAD_REQUEST)
        
        queryset = self.get_queryset()
        current_ids = list(queryset.values_list('id', flat=True))
        
        #check validity
        if set(order) != set(current_ids) or len(order) != len(current_ids):
            return Response({"delail":" order must include all your entry ID "}, status=status.HTTP_400_BAD_REQUEST)
        
        with transaction.atomic():
            for idx, entry_id in enumerate(order, start=1):
                SongEntry.objects.filter(id=entry_id, user=request.user).update(position=idx)
        
        return Response ({"detail":"Reorder Successfully."},status=status.HTTP_200_OK)        