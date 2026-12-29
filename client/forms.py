from django import forms
from .models import Client

class ClientForm(forms.ModelForm):
    check = forms.BooleanField(
        required=False,
    )
    class Meta:
        model = Client

        fields = [
            'internal_code',
            'name',
            'status',
        ]

        widgets = {
            'internal_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'cnpj',
                'placeholder': '00.000.000/0000-00',
                'data-mask': '00.000.000/0000-00'
            }),
            
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome',
                'data-uppercase': 'true'
            }),
            

            'status': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Selecione'
            }),
            
        }