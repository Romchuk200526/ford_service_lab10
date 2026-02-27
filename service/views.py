from django.shortcuts import render
from .models import Client, Car, Repair

def index(request):
    # 1. Дані для таблиці "Клієнти" (company_name, account_num, phone, contact_person)
    clients_data = [
        {
            'company_name': 'ТОВ "Автосвіт"', 
            'account_num': 'UA40300001', 
            'phone': '+380501112233', 
            'contact_person': 'Олександр В.'
        },
        {
            'company_person': 'Петренко Іван', # Використовуємо company_name як ім'я для фізосіб
            'company_name': 'Петренко Іван',
            'account_num': 'UA12500005', 
            'phone': '+380674445566', 
            'contact_person': 'Власник'
        },
        {
            'company_name': 'ФОП Сидоренко', 
            'account_num': 'UA98700009', 
            'phone': '+380937778899', 
            'contact_person': 'Дмитро С.'
        },
    ]
    
    # 2. Дані для таблиці "Автомобілі" (id, model, new_price, client.company_name)
    # Зверніть увагу: ми створюємо вкладений словник для client, щоб працювало c.client.company_name
    cars_data = [
        {'id': 1, 'model': 'Ford Focus 2019', 'new_price': '480 000', 'client': {'company_name': 'Петренко Іван'}},
        {'id': 2, 'model': 'Ford Mustang GT', 'new_price': '1 350 000', 'client': {'company_name': 'ТОВ "Автосвіт"'}},
        {'id': 3, 'model': 'Ford Kuga Hybrid', 'new_price': '1 100 000', 'client': {'company_name': 'ФОП Сидоренко'}},
    ]

    # 3. Дані для таблиці "Список ремонтів" (id, start_date, car.model, car.client.company_name, repair_type, hourly_rate, hours_needed)
    repairs_data = [
        {
            'id': 101, 
            'start_date': '2026-02-20', 
            'car': {'model': 'Ford Focus', 'client': {'company_name': 'Петренко Іван'}}, 
            'repair_type': 'Заміна мастила', 
            'hourly_rate': '650', 
            'hours_needed': '1.5'
        },
        {
            'id': 102, 
            'start_date': '2026-02-25', 
            'car': {'model': 'Ford Mustang', 'client': {'company_name': 'ТОВ "Автосвіт"'}}, 
            'repair_type': 'Діагностика двигуна', 
            'hourly_rate': '900', 
            'hours_needed': '1.0'
        },
        {
            'id': 103, 
            'start_date': '2026-02-27', 
            'car': {'model': 'Ford Kuga', 'client': {'company_name': 'ФОП Сидоренко'}}, 
            'repair_type': 'Ремонт підвіски', 
            'hourly_rate': '750', 
            'hours_needed': '4.0'
        },
    ]

    return render(request, 'index.html', {
        'student_name': 'Ваше Прізвище та Ім’я', 
        'group': 'Ваша Група',
        'clients': clients_data,
        'cars': cars_data,
        'repairs': repairs_data,
    })