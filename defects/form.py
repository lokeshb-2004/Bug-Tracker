from django import forms
from defects.models import defectsdetails
class editdetails(forms.ModelForm):
    defect_id=forms.CharField(max_length=100,disabled=True)
    defect_name=forms.CharField(max_length=100,disabled=True)
    class Meta:
        model = defectsdetails
        fields='__all__'

class addform(forms.ModelForm):
    class Meta:
        model = defectsdetails
        fields ='__all__'
