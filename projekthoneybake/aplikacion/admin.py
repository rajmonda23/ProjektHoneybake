from django.contrib import admin
from .models import *
# Register your models here.
# Register your models here.
admin.site.register(Contact)
admin.site.register(Product)
admin.site.register(Category)
admin.site.register(Item)
admin.site.register(Order)

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'reviewer_name',
        'product',
        'rating',
        'is_approved',
        'created_at',
    )

    list_filter = (
        'rating',
        'is_approved',
        'created_at',
    )

    search_fields = (
        'reviewer_name',
        'product__name',
        'comment',
    )
