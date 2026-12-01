from django.db.models import F, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.views import generic
from django.views.decorators.http import require_POST

from .models import Choice, Question


class IndexView(generic.ListView):
    template_name = "polls/index.html"
    queryset = Question.objects.annotate(total=Sum("choices__votes"))


class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"


class ResultsView(generic.DetailView):
    template_name = "polls/results.html"
    queryset = Question.objects.annotate(total=Sum("choices__votes"))


@require_POST
def vote(request, pk):
    question = get_object_or_404(Question, pk=pk)
    try:
        choice = question.choices.get(pk=request.POST["choice"])
    except (KeyError, ValueError, Choice.DoesNotExist):
        return render(request, "polls/detail.html", {"question": question, "error": "Pick an answer first."})
    # F() adds the vote in the database, so two votes at the same moment both count.
    question.choices.filter(pk=choice.pk).update(votes=F("votes") + 1)
    return redirect("polls:results", pk=question.pk)
