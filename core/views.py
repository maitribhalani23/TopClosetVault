from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from catalog.models import Category, Product


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def consignment(request):
    return render(request, 'consignment.html')


def support(request):
    return render(request, 'support.html')


# Collection Page
def collection(request, category):

    collection_data = get_object_or_404(
        Category,
        slug=category
    )

    products = Product.objects.filter(
        category=collection_data,
        is_active=True
    )

    query = request.GET.get('search', '').strip()
    condition = request.GET.get('condition', '')
    brand = request.GET.get('brand', '')
    price = request.GET.get('price', '')

    # Search by product name or designer
    if query:
        products = products.filter(
            Q(name__icontains=query) |
            Q(designer__icontains=query) |
            Q(product_code__icontains=query)
        )

    # Filter by condition
    if condition:
        products = products.filter(condition=condition)

    # Filter by designer
    if brand:
        products = products.filter(designer=brand)

    # Filter by price

    if price == 'under_10000':
        products = products.filter(price__lt=10000)

    elif price == '10000_25000':
        products = products.filter(
            price__gte=10000,
            price__lt=25000
    )

    elif price == '25000_50000':
        products = products.filter(
            price__gte=25000,
            price__lt=50000
    )

    elif price == '50000_100000':
        products = products.filter(
            price__gte=50000,
            price__lte=100000
    )

    elif price == 'above_100000':
        products = products.filter(price__gt=100000)

    # Get available designers
    designers = Product.objects.filter(
        category=collection_data,
        is_active=True
    ).order_by('designer').values_list(
        'designer', flat=True
    ).distinct()

    return render(request, 'collection.html', {
        'collection': collection_data,
        'products': products,
        'category': category,
        'query': query,
        'condition': condition,
        'brand': brand,
        'price': price,
        'designers': designers
    })


# Product Details Page
def product_details(request, category, product_id):

    collection_data = get_object_or_404(
        Category,
        slug=category
    )

    product = get_object_or_404(
        Product,
        id=product_id,
        category=collection_data,
        is_active=True
    )

    images = product.images.all()

    primary_image = images.filter(
        is_primary=True
    ).first()

    if not primary_image:
        primary_image = images.first()

    return render(request, 'product_details.html', {
        'product': product,
        'category': category,
        'collection': collection_data,
        'images': images,
        'primary_image': primary_image
    })