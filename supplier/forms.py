from django import forms
from .models import Supplier
class SupplierForm(forms.ModelForm):
    check = forms.BooleanField(
        required=False,
    )
    class Meta:
        model = Supplier

        fields = [
            'internalCode',
            'businessName',
            'contactName',
            'contactName',
            'phone',
            'email',
            'SupportUrl',
        ]

        widgets = {
            'internalCode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'cnpj',
                'placeholder': '00.000.000/0000-00',
                'data-mask': '00.000.000/0000-00'
            }),
            
            'businessName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome Fantasia'
            }),
            
            'contactName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Representante'
            }),
            
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '(099)9 9999-9999',
                'data-mask': '(099)9 9999-9999'
            }),

            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'email@email.com.br',
                              
            }),

            'SupportUrl': forms.TelInput(attrs={
                'class': 'form-control',
                'placeholder': 'http://empresa.com.br/suporte',
           
            }),
        }