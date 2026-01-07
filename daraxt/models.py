from django.db import models

# Create your models here.
# 1
class Tree(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
# 2
class AppleTree(models.Model):
    name = models.CharField(max_length=100)
    tree = models.ForeignKey(Tree, on_delete=models.CASCADE)
    fruit_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
   
# 3    
class Cheese(models.Model):
    name = models.CharField(max_length=100)
    milk_type = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# 4
class Milk(models.Model):
    name = models.CharField(max_length=100)
    cheese = models.ManyToManyField(Cheese, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
# 5    
class NutTree(models.Model):
    name = models.CharField(max_length=100)
    tree = models.ForeignKey(Tree, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
# 6
class Kindergarden(models.Model):
    name = models.CharField(max_length=100)
    tree = models.ManyToManyField(Tree, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
# 7
class House(models.Model):
    address = models.CharField(255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Apartment(models.Model):
    house = models.ForeignKey(House, on_delete=models.CASCADE)

class Villa(models.Model):
    house = models.ForeignKey(House, on_delete=models.CASCADE)

# 8
class Fruit(models.Model):
    name = models.CharField(max_length=100)
    tree = models.ForeignKey(Tree, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
# 9
class Village(models.Model):
    name = models.CharField(max_length=100)
    tree = models.OneToOneField(Tree, on_delete=models.CASCADE)
    location = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
    
# 10
class NeighborTree(models.Model):
    tree = models.ManyToManyField(Tree, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)