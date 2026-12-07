from django.contrib import admin

from .models import Order, SavedItem


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("number", "name", "user", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("number", "name", "user__email")


@admin.register(SavedItem)
class SavedItemAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "price")
    search_fields = ("name", "user__email")
