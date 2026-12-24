from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(max_length=100, unique=False)
    email_verified_at = models.DateTimeField(blank=True,null=True)
    is_email_verified = models.BooleanField(default=True)
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100)
    about_me = models.TextField(blank=True,null=True,help_text="Write a short description about yourself.")
    date_of_birth = models.DateField(blank=True,null=True)
    link1 = models.URLField(blank=True,null=True,help_text="Enter the URL of your first social media profile.")
    link2 = models.URLField(blank=True,null=True,help_text="Enter the URL of your second social media profile.")
    link3 = models.URLField(blank=True,null=True,help_text="Enter the URL of your third social media profile.")
    def __str__(self):
        return self.username
    class Meta:
        db_table = 'users'

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee_profile')
    age = models.PositiveIntegerField(default=18)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    position = models.ForeignKey('library.Position', on_delete=models.CASCADE, related_name='employees')
    shift = models.ManyToManyField('library.Shift', blank=True, related_name='employees')
    library=models.ForeignKey('library.Library', on_delete=models.CASCADE, related_name='employees',null=True,blank=True)
    def __str__(self):
        return self.user.username