from django.contrib import admin

from .models import Category, Product, ProductImage


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ('name', 'slug')

    prepopulated_fields = {
        'slug': ('name',)
    }

    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'designer',
        'category',
        'price',
        'product_code',
        'condition',
        'is_active',
        'in_stock'
    )

    list_filter = (
        'category',
        'designer',
        'condition',
        'is_active',
        'in_stock'
    )

    search_fields = (
        'name',
        'designer',
        'product_code'
    )

    list_editable = (
        'is_active',
        'in_stock'
    )

    inlines = [ProductImageInline]


admin.site.site_header = "TopClosetVault Administration"

admin.site.site_title = "TopClosetVault Admin"

admin.site.index_title = "Product Management"