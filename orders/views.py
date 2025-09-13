
from django.shortcuts import render, get_object_or_404
from rest_framework import  generics , status
from rest_framework.response import Response
from .models import Order
from . import serializers
from .serializers import OrderCreationSerializer
from rest_framework.permissions import  IsAuthenticated, IsAuthenticatedOrReadOnly, IsAdminUser
from django.contrib.auth import get_user_model
from drf_yasg.utils import swagger_auto_schema



User= get_user_model()


class HelloOrdersView(generics.GenericAPIView):
    @swagger_auto_schema(operation_summary=" Hello Orders ")
    def get(self,request):
        return Response(data= {"message": "hello Orders"}, status=status.HTTP_200_OK)



class OrderCreateListView(generics.GenericAPIView):
    serializer_class = OrderCreationSerializer
    queryset = Order.objects.all()
    permission_classes = [IsAuthenticatedOrReadOnly]

    @swagger_auto_schema(operation_summary=" List all Orders made")
    def get(self, request):
        orders = Order.objects.all()  
        serializer = self.serializer_class(instance=orders, many=True)  # ✅ passer la queryset
        return Response(data=serializer.data, status=status.HTTP_200_OK)
    @swagger_auto_schema(operation_summary=" Create a New Orders ")
    def post(self, request):
        serializer = self.serializer_class(data=request.data)

        user = request.user

        if serializer.is_valid():
            serializer.save(customer= user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


class OrderDetailView(generics.CreateAPIView):
    serializer_class = serializers.OrderDetailSerializer
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(operation_summary=" Orders Details  ")

    def get(self, request, order_id):

        order = get_object_or_404(Order, pk=order_id)
        serializer = self.serializer_class(instance= order )

        return Response(data=serializer.data, status=status.HTTP_200_OK)
    @swagger_auto_schema(operation_summary=" Update an Order by Id ")
    def put(self, request, order_id):
        data= request.data

        order = get_object_or_404(Order, pk=order_id)
        serializer = self.serializer_class(data=data, instance= order)

        if serializer.is_valid():
            serializer.save()

            return Response(data= serializer.data, status=status.HTTP_200_OK)
        return Response(data= serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(operation_summary="Remove/Delete an Order ")  
    
    def delete(self, request, order_id):
         order = get_object_or_404(Order, pk=order_id)

         order.delete()

         return Response(status=status.HTTP_204_NO_CONTENT)
    


class UpdatdOrderStatus(generics.GenericAPIView):
    serializer_class = serializers.OrderStatusSerializer
    permission_classes  = [IsAdminUser]
    @swagger_auto_schema(operation_summary=" Update an Orders_status  ")
    def put(self, request, order_id):
         order = get_object_or_404(Order, pk=order_id)

         data= request.data

         serializer = self.serializer_class(data=data, instance= order)

         if serializer.is_valid():
             
             serializer.save()
             return Response(data= serializer.data, status=status.HTTP_200_OK)
         return Response(data= serializer.errors, status=status.HTTP_400_BAD_REQUEST)


        

class UserOrdersView(generics.GenericAPIView):
    serializer_class = serializers.OrderDetailSerializer
    @swagger_auto_schema(operation_summary=" Get all orders for a user   ")
    def get(self, request, user_id):
        user= User.objects.get(pk=user_id)

        orders = Order.objects.all().filter(customer= user)
        serializer = self.serializer_class(instance=orders, many=True)

        return Response(data= serializer.data, status=status.HTTP_200_OK)
    


class UserOrdersDetail(generics.GenericAPIView):
    serializer_class = serializers.OrderDetailSerializer
    @swagger_auto_schema(operation_summary="Get a use's specific order ")
    def get(self,request, user_id,  order_id):
        user = User.objects.get(pk=user_id)

        order= Order.objects.all().filter(customer= user).get(pk=order_id)
        serializer = self.serializer_class(instance= order)

        return Response(data=serializer.data, status=status.HTTP_200_OK)




    



