from django import forms
from .models import Application, Service, Company

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['name', 'email', 'service', 'comment']
        widgets = {'comment': forms.Textarea(attrs={'rows': 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['service'].queryset = Service.objects.filter(company=Company.objects.first()).order_by('name')

class StatusForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['status']
