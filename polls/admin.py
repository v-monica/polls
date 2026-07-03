from django.contrib import admin
from .models import Choice, Question

# 1. Definimos cómo se van a mostrar las opciones de forma anidada
class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3  # Esto le dice a Django que muestre espacio para 3 opciones por defecto

# 2. Le pasamos las opciones inline a la configuración de la pregunta
class QuestionAdmin(admin.ModelAdmin):
    fields = ["pub_date", "question_text"]
    inlines = [ChoiceInline]  # <--- Aquí metemos las opciones dentro de la pregunta

# 3. Registramos la pregunta con su nueva configuración
admin.site.register(Question, QuestionAdmin)

# Personalización de títulos
admin.site.site_title = "FSmartIA Admin"
admin.site.site_header = "Panel de Administración de FSmartIA"
admin.site.index_title = "Gestión del Portal de Encuestas"