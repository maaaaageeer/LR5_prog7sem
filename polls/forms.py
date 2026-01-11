from django import forms
from .models import Question, Choice
from django.utils import timezone


class CreatePollForm(forms.Form):
    # Поле для вопроса
    question_text = forms.CharField(
        label='Текст вопроса',
        max_length=200,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите ваш вопрос'})
    )
    
    # Поле для вариантов ответов (каждый с новой строки)
    choices_text = forms.CharField(
        label='Варианты ответов (каждый с новой строки)',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Вариант 1\nВариант 2\nВариант 3',
            'rows': 5
        }),
        help_text='Введите каждый вариант ответа с новой строки.'
    )
    
    def save(self):
        """Метод для сохранения вопроса и вариантов в базе данных."""
        # 1. Создаем и сохраняем новый вопрос с текущей датой
        new_question = Question.objects.create(
            question_text=self.cleaned_data['question_text'],
            pub_date=timezone.now()  # Явно передаем текущее время
        )
        
        # 2. Разбиваем текст из textarea на отдельные строки
        choices_list = self.cleaned_data['choices_text'].split('\n')
        
        # 3. Для каждой непустой строки создаем объект Choice
        for choice_text in choices_list:
            choice_text_stripped = choice_text.strip()
            if choice_text_stripped:
                Choice.objects.create(
                    question=new_question,
                    choice_text=choice_text_stripped,
                    votes=0
                )
        
        return new_question