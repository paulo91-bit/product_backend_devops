# products/views.py
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Product

@csrf_exempt # Note: Disabling CSRF for this simple API. Use proper auth for real projects.
def create_product(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            product = Product.objects.create(
                name=data['name'],
                price=data.get('price', 0)
            )
            response_data = {
                "message": "Product created successfully",
                "product": {
                    "id": product.id,
                    "name": product.name,
                    "price": str(product.price)
                }
            }
            return JsonResponse(response_data, status=201)
        except (KeyError, json.JSONDecodeError):
            return JsonResponse({"error": "Invalid or missing JSON data"}, status=400)

    return JsonResponse({"error": "Only POST method is allowed"}, status=405)



# products/views.py

# ... (keep the existing imports and create_product function) ...

def list_products(request):
    if request.method == 'GET':
        products = Product.objects.all()
        # Convert the QuerySet to a list of dictionaries
        data = [{"id": product.id, "name": product.name, "price": str(product.price)} for product in products]
        return JsonResponse(data, safe=False, status=200)

    return JsonResponse({"error": "Only GET method is allowed"}, status=405)