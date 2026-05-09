from django.http import HttpResponse
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .serializers import DataSerializer
from .models import Data

# Create your views here.
@api_view(['GET', 'POST'])
def data_details(request):

    
    if request.method == 'GET':
        products = Data.objects.all()
        serializer = DataSerializer(products, many=True)
        return Response(serializer.data)

    
    if request.method == 'POST':
        serializer = DataSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)
@api_view(['GET','PUT','DELETE'])
def data_list(request,id):
    try:
        product = Data.objects.get(id=id) 
    except:
        return Response({'Error':"Product not found"})
    if request.method == 'GET':
        serializer = DataSerializer(product)
        return Response(serializer.data)

    if request.method == 'PUT':
        serializer = DataSerializer(product,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.error)
    
    if request.method == 'DELETE':
        product.delete()
        return Response({"message: Product deleted successfully"})
    
    
  