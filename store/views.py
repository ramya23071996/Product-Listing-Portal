from django.shortcuts import render
from .models import Product
from django.db.models import Q
from django.core.paginator import Paginator

def product_list(request):
    query = request.GET.get('q', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    available = request.GET.get('available', '')

    products = Product.objects.all()

    # Search by name or brand
    if query:
        products = products.filter(
            Q(name__icontains=query) | Q(brand__icontains=query)
        )

    # Filter by price range
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)

    # Filter by availability
    if available == '1':
        products = products.filter(is_available=True)
    elif available == '0':
        products = products.filter(is_available=False)

    # Count total results
    total_results = products.count()

    # Paginate: 10 products per page
    paginator = Paginator(products, 10)
    page = request.GET.get('page')
    products = paginator.get_page(page)

    context = {
        'products': products,
        'query': query,
        'min_price': min_price,
        'max_price': max_price,
        'available': available,
        'total_results': total_results,
    }

    return render(request, 'store/product_list.html', context)
