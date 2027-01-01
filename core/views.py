from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from catalog.models import Category, Product


# ==============================
# HOME PAGE
# ==============================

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


# ==============================
# COLLECTION PAGE
# ==============================

def collection(request, category):

    collection_data = get_object_or_404(
        Category,
        slug=category
    )

    products = Product.objects.filter(
        category=collection_data,
        is_active=True
    ).prefetch_related('images')

    # Get search and filter values

    query = request.GET.get('search', '').strip()
    condition = request.GET.get('condition', '')
    brand = request.GET.get('brand', '')
    price = request.GET.get('price', '')

    # ==============================
    # SEARCH PRODUCTS
    # ==============================

    if query:

        products = products.filter(
            Q(name__icontains=query) |
            Q(designer__icontains=query) |
            Q(product_code__icontains=query) |
            Q(product_type__icontains=query)
        )

    # ==============================
    # CONDITION FILTER
    # ==============================

    if condition:

        products = products.filter(
            condition=condition
        )

    # ==============================
    # DESIGNER FILTER
    # ==============================

    if brand:

        products = products.filter(
            designer=brand
        )

    # ==============================
    # PRICE FILTER
    # ==============================

    if price == 'under_10000':

        products = products.filter(
            price__lt=10000
        )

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

        products = products.filter(
            price__gt=100000
        )

    # ==============================
    # AVAILABLE DESIGNERS
    # ==============================

    designers = Product.objects.filter(
        category=collection_data,
        is_active=True
    ).order_by('designer').values_list(
        'designer',
        flat=True
    ).distinct()

    # ==============================
    # SELECT PRIMARY IMAGE
    # ==============================

    for product in products:

        images = list(product.images.all())

        product.primary_image = next(
            (img for img in images if img.is_primary),
            images[0] if images else None
        )

    # ==============================
    # RETURN COLLECTION PAGE
    # ==============================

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


# ==============================
# PRODUCT DETAILS PAGE
# ==============================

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

    # Get all product images

    images = list(product.images.all())

    # Select primary image

    primary_image = next(
        (img for img in images if img.is_primary),
        images[0] if images else None
    )

    # Return product details page

    return render(request, 'product_details.html', {

        'product': product,
        'category': category,
        'collection': collection_data,
        'images': images,
        'primary_image': primary_image

    })