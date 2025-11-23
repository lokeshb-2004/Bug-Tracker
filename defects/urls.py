from django.urls import path
from defects import views

urlpatterns=[
    path('', views.defects_list, name="defects_list"),
    path('text/<int:id>', views.text, name="text"),
    path('edit/<int:id>', views.edit, name="edit"),
    path('adddetails',views.adddetails,name='adddetails'),
    path('filter',views.filter,name='filter')
]


