
from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Despesa, Categoria


class DespesaForm(forms.ModelForm):

    class Meta:
        model = Despesa
        fields = [
            "descricao",
            "valor",
            "categoria",
            "forma_pagamento",
            "status",
            "data",
        ]

        labels = {
            "descricao": "Descrição",
            "valor": "Valor (R$)",
            "categoria": "Categoria",
            "forma_pagamento": "Forma de pagamento",
            "status": "Status",
            "data": "Data da despesa",
        }

        widgets = {
            "descricao": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex.: Conta de energia",
            }),
            "valor": forms.NumberInput(attrs={
                "class": "form-control",
                "step": "0.01",
                "min": "0.01",
            }),
            "categoria": forms.Select(attrs={
                "class": "form-control",
            }),
            "forma_pagamento": forms.Select(attrs={
                "class": "form-control",
            }),
            "status": forms.Select(attrs={
                "class": "form-control",
            }),
            "data": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date",
            }),
        }

    def clean_valor(self):
        valor = self.cleaned_data["valor"]

        if valor <= 0:
            raise ValidationError("O valor da despesa deve ser maior que zero.")

        return valor

    def clean_data(self):
        data = self.cleaned_data["data"]

        if data > timezone.localdate():
            raise ValidationError("A data da despesa não pode ser futura.")

        return data
    
    def save(self, commit=True):
        despesa = super().save(commit=False)

        if despesa.status == "paga" and not despesa.data_pagamento:
            despesa.data_pagamento = timezone.localdate()

        if commit:
            despesa.save()
            self.save_m2m()

        return despesa

class CategoriaForm(forms.ModelForm):

    class Meta:
        model = Categoria
        fields = ["nome"]

        labels = {
            "nome": "Nome da categoria",
        }

        widgets = {
            "nome": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Ex.: Alimentação",
            }),
        }