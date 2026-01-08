from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from .models import BookRental
from .serializers import BookRentalSerializer, BookRentalCreateSerializer, BookRentalReturnSerializer

class BookRentalViewSet(viewsets.ModelViewSet):
    queryset = BookRental.objects.all()
    serializer_class = BookRentalSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return BookRentalCreateSerializer
        elif self.action == 'return_book':
            return BookRentalReturnSerializer
        return BookRentalSerializer
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'member':
            return BookRental.objects.filter(user=user)
        return BookRental.objects.all()
    
    @action(detail=False, methods=['get'])
    def my_rentals(self, request):
        rentals = BookRental.objects.filter(user=request.user)
        serializer = self.get_serializer(rentals, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def active_rentals(self, request):
        rentals = BookRental.objects.filter(status='active')
        serializer = self.get_serializer(rentals, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def overdue_rentals(self, request):
        rentals = BookRental.objects.filter(status='overdue')
        serializer = self.get_serializer(rentals, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def return_book(self, request, pk=None):
        rental = self.get_object()
        
        if rental.status == 'returned':
            return Response({"detail": "This book has already been returned"}, status=status.HTTP_400_BAD_REQUEST)
        
        serializer = self.get_serializer(rental, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.validated_data['return_date'] = timezone.now()
            serializer.validated_data['status'] = 'returned'
            
            # Increase available copies
            book = rental.book
            book.available_copies += 1
            book.is_available = True
            book.save()
            
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'])
    def pay_fine(self, request, pk=None):
        rental = self.get_object()
        amount = request.data.get('amount')
        
        if not amount:
            return Response({"detail": "Amount is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            amount = float(amount)
            if amount < 0:
                return Response({"detail": "Amount must be positive"}, status=status.HTTP_400_BAD_REQUEST)
            
            if amount >= rental.fine_amount:
                rental.fine_amount = 0
            else:
                rental.fine_amount -= amount
            
            rental.save()
            serializer = self.get_serializer(rental)
            return Response(serializer.data)
        except ValueError:
            return Response({"detail": "Invalid amount"}, status=status.HTTP_400_BAD_REQUEST)
