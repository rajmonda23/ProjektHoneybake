from django import forms
from .models import Order, Review


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = [
            "first_name",
            "last_name",
            "email",
            "phone",
            "address",
            "quantity",
            "comment",
        ]

        widgets = {
            "first_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Emri"
            }),
            "last_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Mbiemri"
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Email"
            }),
            "phone": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Numri i telefonit"
            }),
            "address": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Adresa"
            }),
            "quantity": forms.NumberInput(attrs={
                "class": "form-control",
                "min": "1"
            }),
            "comment": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Komenti",
                "rows": 4
            }),
        }


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review

        fields = [
            "reviewer_name",
            "rating",
            "comment",
        ]

        widgets = {
            "reviewer_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Emri juaj"
            }),

            "rating": forms.Select(attrs={
                "class": "form-select"
            }),

            "comment": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Shkruani review-n tuaj...",
                "rows": 4
            }),
        }
