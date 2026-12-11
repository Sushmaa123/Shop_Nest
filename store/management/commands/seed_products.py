from django.core.management.base import BaseCommand
from django.utils.text import slugify
from store.models import Category, Product

CATALOG = {
    'Fashion': [
        ('Classic white sneakers', 'Footwear', '2499', 'photo-1542291026-7eec264c27ff'),
        ("Women's casual jacket", 'Outerwear', '3299', 'photo-1539533018447-63fcce2678e3'),
        ('Minimal leather handbag', 'Accessories', '2899', 'photo-1584917865442-de89df76afd3'),
        ('Cotton summer dress', 'Women clothing', '1999', 'photo-1595777457583-95e059d581b8'),
        ("Men's casual shirt", 'Men clothing', '1499', 'photo-1602810318383-e386cc2a3ccf'),
        ('Classic wrist watch', 'Accessories', '4599', 'photo-1523170335258-f5ed11844a49'),
        ('Blue denim jeans', 'Men clothing', '2199', 'photo-1542272604-787c3835535d'),
        ('Everyday sunglasses', 'Accessories', '1299', 'photo-1511499767150-a48a237f0083'),
        ('Running sports shoes', 'Footwear', '2999', 'photo-1542291026-7eec264c27ff'),
        ('Soft knit sweater', 'Winter wear', '2399', 'photo-1576566588028-4147f3842f27'),
    ],
    'Electronics': [
        ('Wireless headphones', 'Audio', '3999', 'photo-1502982720700-bfff97f2ecac'),
        ('Smart LED desk lamp', 'Home electronics', '1799', 'photo-1509391366360-2e959784a276'),
        ('Portable Bluetooth speaker', 'Audio', '2499', 'photo-1608043152269-423dbba4e7e1'),
        ('4K action camera', 'Cameras', '8999', 'photo-1507525428034-b723cf961d3e'),
        ('Mechanical keyboard', 'Computer accessories', '3499', 'photo-1587829741301-dc798b83add3'),
        ('Wireless mouse', 'Computer accessories', '999', 'photo-1527814050087-3793815479db'),
        ('Fitness smart band', 'Wearables', '2299', 'photo-1575311373937-040b8e1fd5b6'),
        ('USB-C fast charger', 'Accessories', '799', 'photo-1583394838336-acd977736f90'),
        ('Over-ear studio headset', 'Audio', '5299', 'photo-1546435770-a3e426bf472b'),
        ('Portable power bank', 'Accessories', '1599', 'photo-1609091839311-d5365f9ff1c5'),
    ],
    'Mobile': [
        ('Android 5G smartphone', 'Smartphones', '24999', 'photo-1511707171634-5f897ff02aa9'),
        ('Premium smartphone', 'Smartphones', '54999', 'photo-1511707171634-5f897ff02aa9'),
        ('Budget 5G phone', 'Smartphones', '14999', 'photo-1598327105666-5b89351aff97'),
        ('Smartphone protective case', 'Accessories', '499', 'photo-1601599561213-832382fd07ba'),
        ('Tempered glass screen guard', 'Accessories', '299', 'photo-1512499617640-c74ae3a79d37'),
        ('Wireless earbuds', 'Audio', '1999', 'photo-1606220945770-b5b6c2c55bf1'),
        ('Mobile tripod stand', 'Accessories', '899', 'photo-1601924994987-69e26d50dc26'),
        ('Fast charging cable', 'Accessories', '399', 'photo-1583863788434-e58a36330cf0'),
        ('Magnetic car phone holder', 'Accessories', '699', 'photo-1503376780353-7e6692767b70'),
        ('Foldable phone stand', 'Accessories', '349', 'photo-1586953208448-b95a79798f07'),
    ],
    'Food': [
    ('Organic red apples', 'Fresh produce', '249', 'photo-1560806887-1e4cd0b6cbd6'),
    ('Fresh strawberries', 'Fresh produce', '199', 'photo-1464965911861-746a04b4bca6'),
    ('Artisan sourdough bread', 'Bakery', '180', 'photo-1767065888005-cdbfcb4619c3'),
    ('Premium ground coffee', 'Beverages', '499', 'photo-1447933601403-0c6688de566e'),
    ('Mixed nuts snack pack', 'Snacks', '349', 'photo-1789546554700-0248bbb5501f'),
    ('Organic green vegetables', 'Fresh produce', '159', 'photo-1540420773420-3366772f4999'),
    ('Dark chocolate bar', 'Snacks', '149', 'photo-1511381939415-e44015466834'),
    ('Honey jar', 'Pantry', '299', 'photo-1587049352846-4a222e784d38'),
    ('Fresh oranges', 'Fresh produce', '129', 'photo-1547514701-42782101795e'),
    ('Pasta and tomato sauce', 'Pantry', '279', 'photo-1551462147-ff29053bfc14'),
],
}

class Command(BaseCommand):
    help = 'Create the four demo categories and 40 sample products'
    def handle(self, *args, **options):
        for category_name, products in CATALOG.items():
            category, _ = Category.objects.get_or_create(
                slug=slugify(category_name), defaults={'name': category_name, 'description': f'{category_name} collection'}
            )
            for name, subcategory, price, photo_id in products:
                Product.objects.update_or_create(
                    slug=slugify(name),
                    defaults={
                        'category': category, 'name': name,
                        'description': f'{name}. Explore our {subcategory.lower()} selection, chosen for everyday quality and value.',
                        'price': price,
                        'image_url': f'https://images.unsplash.com/{photo_id}?auto=format&fit=crop&w=900&q=85',
                        'stock': 25, 'is_active': True,
                    }
                )
        self.stdout.write(self.style.SUCCESS('Loaded 4 categories and 40 products.'))