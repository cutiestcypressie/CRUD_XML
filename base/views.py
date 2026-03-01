import xml.etree.ElementTree as ET
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Product


@csrf_exempt
def products(request):
    if request.method == "GET":
        products = Product.objects.all()
        response = "<products>"
        for p in products:
            response += f"""
            <product>
                <id>{p.id}</id>
                <name>{p.name}</name>
                <price>{p.price}</price>
                <stock>{p.stock}</stock>
            </product>
            """
        response += "</products>"
        return HttpResponse(response, content_type="application/xml")
   
    elif request.method == "POST":
        try:
            tree = ET.fromstring(request.body)
            name = tree.find("name").text
            price = tree.find("price").text
            stock = tree.find("stock").text


            product = Product.objects.create(
                name=name,
                price=price,
                stock=stock
            )


            response = f"""
            <response>
                <status>success</status>
                <id>{product.id}</id>
            </response>
            """
            return HttpResponse(response, content_type="application/xml")


        except Exception as e:
            return HttpResponse(
                f"<error>{str(e)}</error>",
                content_type="application/xml",
                status=400
            )


@csrf_exempt
def product_detail(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return HttpResponse(
            "<error>Product not found</error>",
            content_type="application/xml",
            status=404
        )


    if request.method == "PUT":
        try:
            tree = ET.fromstring(request.body)
            product.name = tree.find("name").text
            product.price = tree.find("price").text
            product.stock = tree.find("stock").text
            product.save()


            return HttpResponse(
                "<response><status>updated</status></response>",
                content_type="application/xml"
            )
        except Exception as e:
            return HttpResponse(
                f"<error>{str(e)}</error>",
                content_type="application/xml",
                status=400
            )


    elif request.method == "DELETE":
        product.delete()
        return HttpResponse(
            "<response><status>deleted</status></response>",
            content_type="application/xml"
        )


    elif request.method == "GET":  # Optional: get single product
        response = f"""
        <product>
            <id>{product.id}</id>
            <name>{product.name}</name>
            <price>{product.price}</price>
            <stock>{product.stock}</stock>
        </product>
        """
        return HttpResponse(response, content_type="application/xml")
   
    else:
        return HttpResponse(
            "<error>Method not allowed</error>",
            content_type="application/xml",
            status=405
        )
