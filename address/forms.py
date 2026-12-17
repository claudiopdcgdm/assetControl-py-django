from django import forms
from .models import Address

class AddressForm(forms.ModelForm):

    country = forms.CharField(
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control',
            'id': 'id_country'
        })
    )
    
    federation = forms.CharField(
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control',
            'id': 'id_federation'
        })
    )
    
    city = forms.CharField(
        required=False,
        widget=forms.Select(attrs={
            'class': 'form-control',
            'id': 'id_city'
        })
    )
    
    class Meta:
        model = Address

        fields = [
            'cep',
            'street',
            'city',
            'federation',
            'country',
        ]

        widgets = {
            'cep': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '99999-999',
                'data-mask': '99999-999',
            }),

            'street': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Rua'
            }),

            # 'country': forms.Select(attrs={
            #     'class': 'form-control',
            # }),
            
            # 'city': forms.Select(attrs={
            #     'class': 'form-control',
            # }),

            # 'federation': forms.Select(attrs={
            #     'class': 'form-control',
            # }),

            
        }