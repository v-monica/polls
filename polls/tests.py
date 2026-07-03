import datetime
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Choice, Question

class QuestionModelTests(TestCase):
    def test_was_published_recently_with_future_question(self):
        """
        was_published_recently() debe retornar False para preguntas
        cuya fecha de publicación (pub_date) esté en el futuro.
        """
        tiempo_futuro = timezone.now() + datetime.timedelta(days=30)
        pregunta_futura = Question(pub_date=tiempo_futuro)
        self.assertIs(pregunta_futura.was_published_recently(), False)


# --- FUNCIÓN AUXILIAR PARA CREAR PREGUNTAS EN LOS TESTS ---
def create_question(question_text, days):
    """
    Crea una pregunta con el 'question_text' dado y publicada con el
    número de días indicado (negativo para el pasado, positivo para el futuro).
    """
    time = timezone.now() + datetime.timedelta(days=days)
    return Question.objects.create(question_text=question_text, pub_date=time)


# --- PRUEBAS PARA LA VISTA INDEX ---
class QuestionIndexViewTests(TestCase):
    def test_no_questions(self):
        """Si no existen preguntas, se debe mostrar un mensaje apropiado."""
        response = self.client.get(reverse("polls:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No hay encuestas disponibles en este momento.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])

    def test_past_question(self):
        """Las preguntas con fecha de publicación en el pasado se muestran en el index."""
        pregunta_pasada = create_question(question_text="Pregunta del pasado.", days=-30)
        response = self.client.get(reverse("polls:index"))
        self.assertQuerySetEqual(
            response.context["latest_question_list"],
            [pregunta_pasada],
        )

    def test_future_question(self):
        """Las preguntas con fecha de publicación en el futuro NO se deben mostrar."""
        create_question(question_text="Pregunta del futuro.", days=30)
        response = self.client.get(reverse("polls:index"))
        self.assertContains(response, "No hay encuestas disponibles en este momento.")
        self.assertQuerySetEqual(response.context["latest_question_list"], [])
        

# Añade esto al final de polls/tests.py

class QuestionDetailViewTests(TestCase):
    def test_future_question(self):
        """
        La vista de detalle de una pregunta con pub_date en el futuro
        debe retornar un error 404 (No encontrado).
        """
        pregunta_futura = create_question(question_text="Pregunta futura.", days=5)
        url = reverse("polls:detail", args=(pregunta_futura.id,))
        response = self.client.get(url)
        self.assertEqual(response.status_code, 404)

    def test_past_question(self):
        """
        La vista de detalle de una pregunta con pub_date en el pasado
        debe mostrar el texto de la pregunta de manera normal.
        """
        pregunta_pasada = create_question(question_text="Pregunta pasada.", days=-5)
        url = reverse("polls:detail", args=(pregunta_pasada.id,))
        response = self.client.get(url)
        self.assertContains(response, pregunta_pasada.question_text)