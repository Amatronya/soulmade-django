from django.contrib import admin
from .models import Product, Order, Artist, ProcessPost

@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ('name', 'bio')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'price', 'created_at')
    list_filter = ('artist',)

@admin.register(ProcessPost)
class ProcessPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'artist', 'created_at')
    list_filter = ('artist',)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'client_name', 'client_phone', 'status', 'created_at')
    list_editable = ('status',)
    list_filter = ('status',)