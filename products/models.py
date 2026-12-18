from django.db import models
class Category(models.Model):
    catid=models.IntegerField(primary_key=True)
    catnam=models.CharField(max_length=20)
    def __str__(self):
        return self.catnam
class Products(models.Model):
    prdno=models.IntegerField(primary_key=True)
    prdnam=models.CharField(max_length=20)
    price=models.IntegerField()
    picture=models.ImageField(upload_to='images/',null=True)
    desc=models.CharField(max_length=100,null=True)
    video=models.FileField(upload_to='video/',null=True)

    category=models.ForeignKey(Category,on_delete=models.SET_NULL,null=True)
    def __str__(self):
        return self.prdnam
    

# Create your models here.
