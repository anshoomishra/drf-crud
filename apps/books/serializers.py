from rest_framework import serializers
from .models import Book

class BookSerializer(serializers.ModelSerializer):
    library_name = serializers.CharField(source='library.name', read_only=True)
    
    class Meta:
        model = Book
        fields = ['id', 'library', 'library_name', 'title', 'author', 'isbn', 'description', 
                  'category', 'published_year', 'total_copies', 'available_copies', 
                  'cover_image', 'is_available', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class BookCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['library', 'title', 'author', 'isbn', 'description', 'category', 
                  'published_year', 'total_copies', 'cover_image']
    
    def create(self, validated_data):
        book = Book(**validated_data)
        book.available_copies = validated_data.get('total_copies', 1)
        book.save()
        return book
