# core/forms.py
from django import forms
from .models import BlogPost, Transaction, SavingGoal, Category
# core/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ["type", "amount", "category", "note", "date"]
        widgets = {
            "type": forms.Select(attrs={"class": "form-select"}),
            "amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Montant"
            }),
            "category": forms.Select(attrs={"class": "form-select"}),
            "note": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Note (optionnel)"
            }),
            "date": forms.DateTimeInput(attrs={
                "type": "datetime-local",
                "class": "form-control"
            }),
        }


class SavingGoalForm(forms.ModelForm):
    class Meta:
        model = SavingGoal
        fields = ["title", "target_amount", "current_amount", "deadline"]
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nom de l'objectif"
            }),
            "target_amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Montant cible"
            }),
            "current_amount": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Montant actuel"
            }),
            "deadline": forms.DateInput(attrs={
                "type": "date",
                "class": "form-control"
            }),
        }

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ["name", "color"]


class CustomUserCreationForm(UserCreationForm):

    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "Adresse email"
        })
    )

    first_name = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "Prénom"
        })
    )

    last_name = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control form-control-lg",
            "placeholder": "Nom"
        })
    )

    class Meta:
        model = User
        fields = ("username", "email", "first_name", "last_name", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Uniformiser le style pour tous les champs automatiquement
        for name, field in self.fields.items():
            field.widget.attrs.update({
                "class": "form-control form-control-lg",
            })

        # Personnaliser les placeholders
        self.fields["username"].widget.attrs["placeholder"] = "Nom d'utilisateur"
        self.fields["password1"].widget.attrs["placeholder"] = "Mot de passe"
        self.fields["password2"].widget.attrs["placeholder"] = "Confirmer le mot de passe"

        # Labels plus propres
        self.fields["username"].label = "Nom d'utilisateur"
        self.fields["password1"].label = "Mot de passe"
        self.fields["password2"].label = "Confirmation"

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Cette adresse email est déjà utilisée.")
        return email


from django import forms
from django.contrib.auth.forms import AuthenticationForm
from django.utils.translation import gettext_lazy as _

class CustomAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        label=_("Nom d'utilisateur"),
        max_length=150,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Nom d'utilisateur",
        })
    )
    password = forms.CharField(
        label=_("Mot de passe"),
        strip=False,
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "placeholder": "Mot de passe",
        }),
    )


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["image", "title", "slug", "excerpt", "content", "published"]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Titre de l'article"
            }),
            "slug": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Slug (URL)",
            }),
            "excerpt": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Résumé (optionnel)",
                "rows": 3
            }),
            "content": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Contenu de l'article",
                "rows": 6
            }),
            "published": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            })
        }

    def clean_slug(self):
        slug = self.cleaned_data.get("slug")
        if BlogPost.objects.filter(slug=slug).exists():
            raise forms.ValidationError("Ce slug existe déjà.")
        return slug
