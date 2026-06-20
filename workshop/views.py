from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Product, Order, Artist, ProcessPost
from .forms import RegisterForm, ArtistProfileForm, ProductForm, ProcessPostForm

# Главная витрина платформы
def index(request):
    products = Product.objects.all().order_by('-created_at')
    artists = Artist.objects.all()
    tracked_orders = None
    search_phone = request.GET.get('track_phone')

    # WIP-трекер
    if search_phone:
        tracked_orders = Order.objects.filter(client_phone__icontains=search_phone.strip())

    # Создание заказа клиентом
    if request.method == 'POST' and 'product_id' in request.POST:
        product_id = request.POST.get('product_id')
        product = get_object_or_404(Product, id=product_id)
        Order.objects.create(
            product=product,
            client_name=request.POST.get('name'),
            client_phone=request.POST.get('phone'),
            comment=request.POST.get('comment', '')
        )
        return render(request, 'workshop/success.html', {'product': product})

    return render(request, 'workshop/index.html', {
        'products': products, 
        'artists': artists, 
        'tracked_orders': tracked_orders, 
        'search_phone': search_phone
    })

# Профиль художника
def artist_detail(request, artist_id):
    artist = get_object_or_404(Artist, id=artist_id)
    products = artist.products.all()
    posts = artist.posts.all().order_by('-created_at')
    return render(request, 'workshop/artist_detail.html', {
        'artist': artist,
        'products': products,
        'posts': posts
    })

# Регистрация автора
def register(request):
    if request.method == 'POST':
        user_form = RegisterForm(request.POST)
        profile_form = ArtistProfileForm(request.POST, request.FILES)
        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password'])
            user.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            login(request, user)
            return redirect('dashboard')
    else:
        user_form = RegisterForm()
        profile_form = ArtistProfileForm()
    return render(request, 'workshop/register.html', {'user_form': user_form, 'profile_form': profile_form})

# Вход автора
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'workshop/login.html', {'form': form})

# Выход автора
def user_logout(request):
    logout(request)
    return redirect('index')

# Закрытый личный кабинет автора (Студия)
@login_required
def dashboard(request):
    artist = get_object_or_404(Artist, user=request.user)
    my_products = artist.products.all()
    my_posts = artist.posts.all().order_by('-created_at')
    
    # 💥 НОВИНКА: Выбираем только те заказы, которые сделаны на продукты ДАННОГО художника
    my_orders = Order.objects.filter(product__artist=artist).order_by('-created_at')
    
    product_form = ProductForm()
    post_form = ProcessPostForm()
    
    if request.method == 'POST':
        if 'add_product' in request.POST:
            product_form = ProductForm(request.POST, request.FILES)
            if product_form.is_valid():
                product = product_form.save(commit=False)
                product.artist = artist
                product.save()
                return redirect('dashboard')
        elif 'add_post' in request.POST:
            post_form = ProcessPostForm(request.POST, request.FILES)
            if post_form.is_valid():
                post = post_form.save(commit=False)
                post.artist = artist
                post.save()
                return redirect('dashboard')
        
    return render(request, 'workshop/dashboard.html', {
        'artist': artist,
        'products': my_products,
        'posts': my_posts,
        'orders': my_orders, # Передаем заказы в шаблон!
        'product_form': product_form,
        'post_form': post_form
    })

# 💥 НОВИНКА: Удаление изделия автором
@login_required
def delete_product(request, product_id):
    artist = get_object_or_404(Artist, user=request.user)
    product = get_object_or_404(Product, id=product_id, artist=artist)
    product.delete()
    return redirect('dashboard')

# 💥 НОВИНКА: Удаление поста процесса автором
@login_required
def delete_post(request, post_id):
    artist = get_object_or_404(Artist, user=request.user)
    post = get_object_or_404(ProcessPost, id=post_id, artist=artist)
    post.delete()
    return redirect('dashboard')

# 💥 НОВИНКА: Обновление статуса заказа художником в один клик
@login_required
def update_order_status(request, order_id):
    artist = get_object_or_404(Artist, user=request.user)
    # Ищем заказ и гарантируем, что этот заказ относится к продукту именно этого художника
    order = get_object_or_404(Order, id=order_id, product__artist=artist)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Order.STATUS_CHOICES):
            order.status = new_status
            order.save()
            
    return redirect('dashboard')