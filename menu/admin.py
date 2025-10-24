
from django.contrib import admin
from .models import Restaurant, MenuItem, Order, OrderItem

class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('name','restaurant','price','available')
    list_filter = ('restaurant','available')
    search_fields = ('name','description')

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    readonly_fields = ('price',)
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','name','email','created_at','paid','total')
    inlines = [OrderItemInline]
    readonly_fields = ('created_at','total')

admin.site.register(Restaurant)
admin.site.register(MenuItem, MenuItemAdmin)
