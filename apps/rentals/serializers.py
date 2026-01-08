from rest_framework import serializers
from .models import BookRental

class BookRentalSerializer(serializers.ModelSerializer):
    book_title = serializers.CharField(source='book.title', read_only=True)
    user_name = serializers.CharField(source='user.username', read_only=True)
    author = serializers.CharField(source='book.author', read_only=True)
    
    class Meta:
        model = BookRental
        fields = ['id', 'book', 'book_title', 'author', 'user', 'user_name', 'rental_date', 
                  'due_date', 'return_date', 'status', 'fine_amount', 'notes', 'created_at', 'updated_at']
        read_only_fields = ['id', 'rental_date', 'fine_amount', 'created_at', 'updated_at']

class BookRentalCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookRental
        fields = ['book', 'notes']
    
    def create(self, validated_data):
        request = self.context.get('request')
        validated_data['user'] = request.user
        
        book = validated_data['book']
        if book.available_copies <= 0:
            raise serializers.ValidationError("This book is not available for rental")
        
        # Create rental
        rental = BookRental(**validated_data)
        rental.save()
        
        # Decrease available copies
        book.available_copies -= 1
        if book.available_copies == 0:
            book.is_available = False
        book.save()
        
        return rental

class BookRentalReturnSerializer(serializers.ModelSerializer):
    class Meta:
        model = BookRental
        fields = ['return_date', 'notes']
