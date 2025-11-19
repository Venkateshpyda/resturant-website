from django.contrib import admin
from .models import *
# Register your models here.

class BookTableAdmin(admin.ModelAdmin):
    list_display = ('Name', 'Phone_number', 'Email', 'Total_person', 'Booking_date')
    search_fields = ('Name', 'Email')
    list_filter = ('Booking_date',)
    ordering = ('-Booking_date',)
admin.site.register(BookTable,BookTableAdmin)
admin.site.register(ItemList)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['Item_name', 'Price', 'Category']
    search_fields = ['Item_name']
    list_filter = ['Category']
admin.site.register(Items,ItemAdmin)
admin.site.register(Cart)
admin.site.register(Feedback)

  