from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.contrib.auth.models import AbstractUser

class UserProfile(AbstractUser):
    user_name = models.CharField(max_length=100)
    phone_number = PhoneNumberField(null=True, blank=True)
    RoleChoices = (
    ('seller', 'seller'),
    ('buyer', 'buyer'),
    )
    role = models.CharField(max_length=100, choices=RoleChoices, default='buyer')
    date_register = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    PropertyTypeChoices = (
        ('apartment', 'apartment'),
        ('house', 'house'),
        ('commercial ', 'commercial '),
    )
    property_type = models.CharField(max_length=40, choices=PropertyTypeChoices, default='house')
    address = models.CharField(max_length=100)
    area = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.PositiveIntegerField(default=0)
    rooms = models.IntegerField()
    floor = models.IntegerField()
    total_floors = models.IntegerField()
    ConditionChoices = (
    ('average', 'average'),
    ('good', 'good'),
    ('euro_repair', 'euro_repair'),
    )
    condition = models.CharField(max_length=20, choices=ConditionChoices)
    documents = models.BooleanField(default=False)
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='properties')




class Region(models.Model):
    region_name = models.CharField(max_length=100)


class City(models.Model):
    city_name = models.CharField(max_length=100)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='region_city')


class District(models.Model):
    district_name = models.CharField(max_length=100)
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='city_district')


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='image_property')
    image = models.ImageField(upload_to='property_image')


class Review(models.Model):
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='reviews_written')
    seller = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='reviews_received')
    RatingChoices = (
    (1, '1'),
    (2, '2'),
    (3, '3'),
    (4, '4'),
    (5, '5')
    )
    rating = models.PositiveSmallIntegerField(choices=RatingChoices)
    comment = models.TextField()