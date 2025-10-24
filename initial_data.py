
# This script can be run to auto-create sample restaurants and menu items.
# Usage: python manage.py shell < initial_data.py
from menu.models import Restaurant, MenuItem
r1 = Restaurant.objects.create(name='Spice House', description='Tasty Indian street food')
r2 = Restaurant.objects.create(name='Pasta Palace', description='Italian favorites')
MenuItem.objects.create(restaurant=r1, name='Paneer Tikka', description='Grilled cottage cheese', price=199.00)
MenuItem.objects.create(restaurant=r1, name='Masala Dosa', description='Crispy dosa with potato masala', price=129.00)
MenuItem.objects.create(restaurant=r2, name='Margherita Pizza', description='Classic cheese & tomato', price=399.00)
MenuItem.objects.create(restaurant=r2, name='Spaghetti Carbonara', description='Creamy pasta with bacon', price=349.00)
print('Sample data created.')
