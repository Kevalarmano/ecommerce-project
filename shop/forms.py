from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Store, Product, Review


class RegisterForm(UserCreationForm):
    role = forms.ChoiceField(choices=User.Role.choices)

    class Meta:
        model = User
        fields = ("username", "email", "role", "password1", "password2")


class StoreForm(forms.ModelForm):
    class Meta:
        model = Store
        fields = ("name", "description")


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ("name", "description", "price", "stock")


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ("rating", "comment")

    def clean_rating(self):
        r = self.cleaned_data["rating"]
        if r < 1 or r > 5:
            raise forms.ValidationError("Rating must be between 1 and 5.")
        return r
