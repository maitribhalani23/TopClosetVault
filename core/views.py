from django.shortcuts import render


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


def get_collections():

    collections = {

        'handbags': {
            'title': 'Designer Handbags',
            'description': 'Timeless accessories',
            'products': [
                {
                    'name': 'Classic Brown Handbag',
                    'brand': 'Designer Collection',
                    'price': 25000,
                    'condition': 'Excellent',
                    'image': 'images/handbags/handbag1.jpg'
                },
                {
                    'name': 'Classic Black Handbag',
                    'brand': 'Designer Collection',
                    'price': 32000,
                    'condition': 'Like New',
                    'image': 'images/handbags/handbag2.jpg'
                }
            ]
        },

        'watches': {
            'title': 'Luxury Watches',
            'description': 'Exceptional timepieces',
            'products': [
                {
                    'name': 'Classic Gold Watch',
                    'brand': 'Luxury Collection',
                    'price': 45000,
                    'condition': 'Excellent',
                    'image': 'images/watches/watch1.jpg'
                },
                {
                    'name': 'Silver Blue Dial Watch',
                    'brand': 'Luxury Collection',
                    'price': 58000,
                    'condition': 'Like New',
                    'image': 'images/watches/watch2.jpg'
                }
            ]
        },

        'clothing': {
            'title': 'Designer Clothing',
            'description': 'Elevated fashion',
            'products': [
                {
                    'name': 'Elegant Black Dress',
                    'brand': 'Designer Collection',
                    'price': 18000,
                    'condition': 'Excellent',
                    'image': 'images/clothing/clothing1.jpg'
                },
                {
                    'name': 'Premium Beige Blazer',
                    'brand': 'Designer Collection',
                    'price': 22000,
                    'condition': 'Like New',
                    'image': 'images/clothing/clothing2.jpg'
                }
            ]
        },

        'footwear': {
            'title': 'Luxury Footwear',
            'description': 'Signature styles',
            'products': [
                {
                    'name': 'Premium White Sneakers',
                    'brand': 'Luxury Collection',
                    'price': 15000,
                    'condition': 'Excellent',
                    'image': 'images/footwear/footwear1.jpg'
                },
                {
                    'name': 'Luxury Black Heels',
                    'brand': 'Luxury Collection',
                    'price': 19000,
                    'condition': 'Like New',
                    'image': 'images/footwear/footwear2.jpg'
                }
            ]
        }

    }

    # Assign a unique ID within each collection
    for collection_data in collections.values():
        for index, product in enumerate(collection_data['products']):
            product['id'] = index

    return collections


def collection(request, category):

    collections = get_collections()

    collection_data = collections.get(category)

    if collection_data is None:
        return render(request, 'home.html')

    query = request.GET.get('search', '').strip()
    condition = request.GET.get('condition', '')
    brand = request.GET.get('brand', '')
    price = request.GET.get('price', '')

    # Search by name or brand
    if query:
        collection_data['products'] = [
            product for product in collection_data['products']
            if query.lower() in product['name'].lower()
            or query.lower() in product['brand'].lower()
        ]

    # Filter by condition
    if condition:
        collection_data['products'] = [
            product for product in collection_data['products']
            if product['condition'] == condition
        ]

    # Filter by brand
    if brand:
        collection_data['products'] = [
            product for product in collection_data['products']
            if product['brand'] == brand
        ]

    # Filter by price
    if price == 'low':
        collection_data['products'] = [
            product for product in collection_data['products']
            if product['price'] < 20000
        ]

    elif price == 'medium':
        collection_data['products'] = [
            product for product in collection_data['products']
            if 20000 <= product['price'] <= 50000
        ]

    elif price == 'high':
        collection_data['products'] = [
            product for product in collection_data['products']
            if product['price'] > 50000
        ]

    return render(request, 'collection.html', {
        'collection': collection_data,
        'category': category,
        'query': query,
        'condition': condition,
        'brand': brand,
        'price': price
    })


def product_details(request, category, product_id):

    collections = get_collections()

    collection_data = collections.get(category)

    if collection_data is None:
        return render(request, 'home.html')

    products = collection_data['products']

    if product_id < 0 or product_id >= len(products):
        return render(request, 'home.html')

    product = products[product_id]

    return render(request, 'product_details.html', {
        'product': product,
        'category': category,
        'collection': collection_data
    })