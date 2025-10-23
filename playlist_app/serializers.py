from rest_framework import serializers
from .models import MovieEntry, SongEntry
from . import tmdb
from django.db.models import F
from django.db import transaction



class MovieEntrySerializer(serializers.ModelSerializer):
    tmdb_id =serializers.IntegerField(write_only =True)
    user = serializers.HiddenField(default = serializers.CurrentUserDefault())
    
    class Meta:
        model = MovieEntry
        fields = '__all__'

        read_only_fields = ['id','poster_path','release_date','create_at','update_at'] 
        
    def validate_tmdb_id(self, value):
        try:
            details = tmdb.get_movie_details(value)
        except Exception:
            raise serializers.ValidationError("Invalid TMDB ID or TMDB service error")
        self._tmdb_details = details
        return value
    
    def validate(self, data):
        user = self.context['request'].user
        count = MovieEntry.objects.filter(user=user).count()
        if self.instance is None and count >=10:
            raise serializers.ValidationError(" You have already 10 movies in the list")
        return data
    
    def update(self, instance, validated_data):
        new_position = validated_data.pop('position',None)
        
        if new_position and new_position != instance.position:
            user = instance.user 
            query_set = MovieEntry.objects.filter(user=user).exclude(pk=instance.pk)
           
            # move upward
            if new_position < instance.position:
                query_set.filter(position__gte=new_position, position__lt=instance.position).update(position=F('position') + 1)
           
            # move Downward
            else:
                query_set.filter(position__lte=new_position, position__gt=instance.position).update(position=F('position') - 1)
           
            instance.position = new_position
        
        for attr, value in validated_data.items():
            setattr(instance,attr,value)
        
        instance.save()
        return instance

class SongEntrySerializer(serializers.ModelSerializer):
    tmdb_id =serializers.IntegerField(write_only =True)
    user = serializers.HiddenField(default = serializers.CurrentUserDefault())
    
    class Meta:
        model = SongEntry
        fields = '__all__'

        read_only_fields = ['id','poster_path','release_date','create_at','update_at'] 
        
    def validate_tmdb_id(self, value):
        try:
            details = tmdb.get_movie_details(value)
        except Exception:
            raise serializers.ValidationError("Invalid TMDB ID or TMDB service error")
        self._tmdb_details = details
        return value
    
    def validate(self, data):
        user = self.context['request'].user
        count =SongEntry.objects.filter(user=user).count()
        if self.instance is None and count >=10:
            raise serializers.ValidationError(" You have already 10 movies in the list")
        return data
    
    def update(self, instance, validated_data):
        new_position = validated_data.pop('position',None)
        
        if new_position and new_position != instance.position:
            user = instance.user 
            query_set = SongEntry.objects.filter(user=user).exclude(pk=instance.pk)
           
            # move upward
            if new_position < instance.position:
                query_set.filter(position__gte=new_position, position__lt=instance.position).update(position=F('position') + 1)
           
            # move Downward
            else:
                query_set.filter(position__lte=new_position, position__gt=instance.position).update(position=F('position') - 1)
           
            instance.position = new_position
        
        for attr, value in validated_data.items():
            setattr(instance,attr,value)
        
        instance.save()
        return instance

