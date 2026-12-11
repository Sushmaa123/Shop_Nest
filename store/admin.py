from django.contrib import admin
from .models import Category, Product, Order, OrderItem, WishlistItem
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display=("name","slug"); prepopulated_fields={"slug":("name",)}
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display=("name","category","price","stock","is_active")
    list_filter=("category","is_active"); search_fields=("name","description"); prepopulated_fields={"slug":("name",)}
class OrderItemInline(admin.TabularInline):
    model=OrderItem; extra=0; readonly_fields=("product","quantity","unit_price")
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display=("id","customer_name","email","total","payment_status","status","created_at")
    list_filter=("payment_status","status","created_at"); search_fields=("customer_name","email","razorpay_payment_id")
    inlines=[OrderItemInline]
@admin.register(WishlistItem)
class WishlistAdmin(admin.ModelAdmin):
    list_display=("user","product","created_at"); search_fields=("user__username","product__name")
