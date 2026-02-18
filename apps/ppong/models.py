from django.db import models

# Create your models here.
class CompanyInfo(models.Model):
    name = models.CharField(max_length=100, verbose_name="название компании")
    about = models.TextField(verbose_name="краткое описание компании")
    logo = models.FileField(upload_to='companyinfo',verbose_name="логотип компании")
    address = models.CharField(max_length=1000, verbose_name="адрес компании")
    email = models.EmailField(verbose_name="контактный email")
    phone = models.IntegerField(verbose_name="номер телефона")
    working_hours = models.IntegerField(verbose_name="время работы")

    class Meta:
        verbose_name = "Информация о компании"
        verbose_name_plural = "Информации о компаний"
