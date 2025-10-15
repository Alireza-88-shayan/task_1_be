from django.db import models
from django_jalali.db import models as jmodels
from django.contrib.auth.models import AbstractUser

# Create your models here.

#-----------------------book_class--------------------------

class Book(models.Model):
    title = models.CharField(max_length=127, null=True, verbose_name='تیتر')
    author = models.ForeignKey("Author", on_delete=models.SET_NULL, related_name="blogs", null=True, verbose_name='نویسنده')
    description = models.TextField(max_length=2047, null=True, verbose_name='توضیحات')
    publisher = models.ForeignKey("Publisher", on_delete=models.SET_NULL, related_name="blogs", null=True, verbose_name='ناشر')
    is_available = models.BooleanField(verbose_name='آیا موجود است')
    category = models.ManyToManyField("Category", verbose_name='دسته بندی')
    publish_date = jmodels.jDateTimeField(null=True, verbose_name='تاریخ انتشار')
    picture = models.ImageField(null=True, verbose_name='تصویر')

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "کتاب"
        verbose_name_plural = "کتاب ها"

#-----------------------author_class--------------------------
class Author(AbstractUser):
    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    class Meta:
        verbose_name = "نویسنده"
        verbose_name_plural = "نویسندگان"

#-----------------------publisher_class--------------------------
class Publisher(models.Model):
    name = models.CharField(max_length=127, null=True, verbose_name='نام')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "ناشر"
        verbose_name_plural = "ناشران"

#-----------------------category_class--------------------------
class Category(models.Model):
    name = models.CharField(max_length=127, null=True, verbose_name='نام')
    
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "دسته بندی"
        verbose_name_plural = "دسته بندی ها"