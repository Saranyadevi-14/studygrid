from django import forms
from .models import Note

class NoteUploadForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = [
            'student_type', 'note_type', 'class_field', 'term', 'exam_type', 'medium',
            'subject', 'title', 'description', 'file', 'department', 
            'semester', 'year', 'tags'
        ]
        widgets = { ... }  # already correct

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Make all conditional fields not-required by default
        self.fields['title'].required = False
        self.fields['department'].required = False
        self.fields['semester'].required = False
        self.fields['year'].required = False
        self.fields['tags'].required = False
        self.fields['class_field'].required = False
        self.fields['term'].required = False
        self.fields['exam_type'].required = False
        self.fields['medium'].required = False
