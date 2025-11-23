from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class defectsdetails(models.Model):
    defect_id=models.CharField(max_length=100)
    defect_name=models.CharField(max_length=100)
    assigned_by=models.CharField(max_length=100)
    assigned_to=models.CharField(max_length=100)
    description=models.TextField()
    defect_status=models.CharField(max_length=100)
    priority=models.CharField(max_length=100)
    assgin_date=models.DateField(auto_now_add=True)
    edit=models.CharField(max_length=100)

    def __str__(self):
        return self.defect_name

class develop(models.Model):
    dev_name=models.ForeignKey(User,on_delete=models.CASCADE)
    designation=models.CharField(max_length=100)
    exp=models.PositiveIntegerField()
    is_admin=models.BooleanField(default=False)


class tester(models.Model):
    test_name=models.ForeignKey(User,on_delete=models.CASCADE)
    designation=models.CharField(max_length=100)
    exp=models.PositiveIntegerField()
    is_admin=models.BooleanField(default=False)


class defect_screen(models.Model):
    defect=models.ForeignKey(defectsdetails, on_delete=models.CASCADE)
    defect_img=models.ImageField(upload_to='defect_images/', null=True, blank=True)






