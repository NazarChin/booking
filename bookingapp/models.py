from django.db import models


class Apartment(models.Model): 
    ROOM_TYPE_CHOICES = [
        ("single", "Одномісний"),
        ("double", "Двомісний"),
        ("suite", "Люкс"),
        ("penthouse", "Пентхаус"),
        ("studio", "Студія"),
        ("family", "Сімейний"),
        ("deluxe", "Делюкс"),
        ("executive", "Екзек'ютив"),
        ("presidential", "Президентський"),
        ("villa", "Вілла"),
        ("cottage", "Котедж"),
        ("bungalow", "Бунгало"),
        ("townhouse", "Таунхаус"),
        ("chalet", "Шале"),
        ("resort", "Курортний номер"),
    ]

    name = models.CharField(max_length=100)
    description = models.TextField()
    location = models.CharField(max_length=100)
    image = models.ImageField(upload_to="appartments/", null=True,blank=True)
    capacity = models.IntegerField()
    price_per_night = models.DecimalField(max_digits=8, decimal_places=2)
    room_type = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICES)

    def __str__(self):
        return f'{self.name}, {self.location}, {self.capacity} people, {self.price_per_night} price/night, {self.room_type}'

class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Очікується підтвердження"),
        ("confirmed", "Підтверджено"),
        ("cancelled", "Скасовано"),
    ] 
    room = models.ForeignKey(Apartment, on_delete=models.CASCADE, related_name="bookings")
    start_date = models.DateField()
    end_date = models.DateField()
    customer_name = models.CharField(max_length=100)
    customer_email = models.EmailField(null=True, blank=True)
    customer_phone = models.CharField(max_length=20)
    total_price = models.DecimalField(max_digits=8, decimal_places=2)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE, related_name='bookings', null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Booking for {self.customer_name} ({self.customer_email}) from {self.start_date} to {self.end_date} - Status: {self.status}'