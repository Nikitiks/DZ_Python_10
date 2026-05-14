from django import forms

class InstitutionForm(forms.Form):

    name_field = forms.CharField(label="Institution", required=True, widget=forms.widgets.TextInput(attrs={"class": "validate"}))

    date_field = forms.DateField(label="Date", required=True, widget=forms.widgets.TextInput(attrs={"class": "validate"}))

    participants_field = forms.EmailField(label="Participant email",required=False,
        widget=forms.EmailInput(attrs={"class": "validate"}))