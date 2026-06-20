from django.forms import BooleanField, CheckboxSelectMultiple, ModelForm
from publications.models import Publication


class StyleFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field, BooleanField):
                field.widget.attrs["class"] = "form-check-input"
            elif isinstance(field.widget, CheckboxSelectMultiple):
                pass
            else:
                field.widget.attrs["class"] = "form-control"


class PublicationsForm(StyleFormMixin, ModelForm):
    class Meta:
        model = Publication
        fields = "__all__"
        exclude = ["author", "views_count", "created_at", "updated_at"]
