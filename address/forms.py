from django import forms
from .models import Address

class AddressForm(forms.ModelForm):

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

            'city': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Cidade'
            }),

            'federation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Unidade Federativa'
            }),

            'country': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'País'
            }),

        }