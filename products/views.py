from django.core.serializers import serialize
from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view

from .models import Product
from .serializers import ProductSerializer
from rest_framework.exceptions import ValidationError

@api_view(['GET'])
def get_info(request):
    data={
        'success':True,
        'message':'hammasi joyida'
    }
    return Response(data)


@api_view(['POST',  ])
def create_product(request):
    serializer=ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()

        data={
            "success":True,
            "message":"product yaratildi",
            "data":serializer.data
        }

        return Response(data)
    raise ValidationError(serializer.errors)



@api_view(['GET'])
def list_product(request):
    try:
        products=Product.objects.all().order_by('-id')
    except Exception as e:
        raise ValidationError('malumot yoq')
    else:
        serializer=ProductSerializer(products,many=True)

        data = {
            "success": True,
            "message": "products",
            "data": serializer.data
        }

        return Response(data)



@api_view(['GET'])
def detail_product(request,pk):
    product=Product.objects.filter(pk=pk).first()
    if product is None:
        raise ValidationError('malumot topilmadi')
    serializer=ProductSerializer(product)

    data={
        "success":True,
        "message":"Product",
        "data":serializer.data
    }
    return Response(data)




@api_view(['PUT'])
def update_product(request,pk):
    product=Product.objects.filter(pk=pk).first()
    if product is None:
        raise ValidationError('malumot topilmadi')

    serializer=ProductSerializer(product,request.data)
    if serializer.is_valid():
        serializer.save()

        data={
            "success":True,
            "message":"product yangilandi",
            "data":serializer.data
        }

        return Response(data)
    raise ValidationError(serializer.errors)




@api_view(['PATCH'])
def patch_product(request,pk):
    product=Product.objects.filter(pk=pk).first()
    if product is None:
        raise ValidationError('malumot topilmadi')

    serializer=ProductSerializer(product,request.data,partial=True)
    if serializer.is_valid():
        serializer.save()

        data={
            "success":True,
            "message":"product yangilandi",
            "data":serializer.data
        }

        return Response(data)
    raise ValidationError(serializer.errors)


@api_view(['DELETE'])
def delete_product(request, pk):
    product = Product.objects.filter(pk=pk).first()

    if product is None:
        raise ValidationError('Oʻchirilishi kerak boʻlgan mahsulot topilmadi')
    product.delete()

    data = {
        "success": True,
        "message": "Mahsulot muvaffaqiyatli oʻchirildi"
    }

    return Response(data)