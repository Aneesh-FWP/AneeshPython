from django import forms
class inputforms(forms.Form):
    input1 = forms.IntegerField(min_value=1, max_value=10, label="Enter first number")
    input2 = forms.IntegerField(min_value=1, max_value=10, label="Enter second number")
