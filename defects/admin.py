from django.contrib import admin
from defects.models import defectsdetails, develop, tester,defect_screen

# Register your models here.
admin.site.register(defectsdetails)
admin.site.register(develop)
admin.site.register(tester)
admin.site.register(defect_screen)

