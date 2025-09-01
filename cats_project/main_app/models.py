from django.db import models

# Create your models here.

class Cat(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=1)


    class Meta:
        db_table ='cats'

    def __str__(self):
        return f"{self.name}"    

class Vet(models.Model):
    name = models.CharField(max_length=150)
    years_of_experince = models.IntegerField(default=1)

    cat = models.ForeignKey(Cat, on_delete=models.CASCADE, related_name='vets')

    class Meta:
        db_table = 'vets'
    
    def __str__(self):
        return self.name
