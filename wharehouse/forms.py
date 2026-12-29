from django import forms
from .models import WhareHouse


class WhareHouseForm(forms.ModelForm):
    check = forms.BooleanField(
        required=False,
    )

    class Meta:
        model = WhareHouse

        fields = [
            'internalCode',
            'businessName',
            'address',
            # 'sector',
        ]

        widgets = {
            'internalCode': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '00.000.000/0000-00',
                'data-mask': '00.000.000/0000-00'
            }),

            'businessName': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nome fantasia / Localidade',
                'data-uppercase': 'true'
            }),

            'address': forms.Select(attrs={
                'class': 'form-control select2',
                'placeholder': 'Selecione',
                'data-field': 'generic-select'
            }),

            # 'sector': forms.SelectMultiple(attrs={
            #     'class': 'form-control',
            #     'placeholder': 'Selecione'
            # }),
            
        }