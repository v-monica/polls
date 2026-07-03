from django.db import models
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.utils import timezone
from django.views import generic
from .models import Choice, Question

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Retorna las últimas cinco preguntas publicadas."""
        return Question.objects.filter(pub_date__lte=timezone.now()).order_by("-pub_date")[:5]

class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"

    def get_queryset(self):
        """
        Excluye cualquier pregunta que no haya sido publicada todavía.
        """
        return Question.objects.filter(pub_date__lte=timezone.now())

class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"

def vote(request, question_id):
    pregunta = get_object_or_404(Question, pk=question_id)
    try:
        opcion_seleccionada = pregunta.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        return render(request, "polls/detail.html", {
            "question": pregunta,
            "error_message": "¡No seleccionaste ninguna opción! Por favor, elige una antes de votar.",
        })
    else:
        opcion_seleccionada.votes = models.F("votes") + 1
        opcion_seleccionada.save()
        return HttpResponseRedirect(reverse("polls:results", args=(pregunta.id,)))