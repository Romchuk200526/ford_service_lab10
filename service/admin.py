from django.contrib import admin
from .models import Client, Car, Repair

@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'account_num', 'phone', 'contact_person')

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('model', 'new_price', 'client')

@admin.register(Repair)
class RepairAdmin(admin.ModelAdmin):
    list_display = ('id', 'start_date', 'car', 'repair_type', 'hourly_rate', 'hours_needed')