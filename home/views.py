from django.shortcuts import render, redirect, get_object_or_404
from .forms import DecisionUpdateForm as DecisionForms
from .models import Decision

def home(request):
    decisions = Decision.objects.all().order_by('id')
        
    title = request.GET.get("title")
    mood = request.GET.get("mood")
    importance = request.GET.get("importance")
    is_successful = request.GET.get("is_successful")

    if title:
        decisions = decisions.filter(title__icontains=title)
    if mood:
        decisions = decisions.filter(mood=mood)
    if importance:
        decisions = decisions.filter(importance=importance)
    if is_successful == "true":
        decisions = decisions.filter(is_successful=True)
    elif is_successful == "false":
        decisions = decisions.filter(is_successful=False)
        
    context = {
        'decisions': decisions
    }
    return render(request, 'index.html', context=context)

def decision_create(request):
    if request.method == 'POST':
        print('to\'g\'ri!')
        forms = DecisionForms(request.POST)
        if forms.is_valid():
            forms.save()
            return redirect('home')
        else:
            print('xato!')
    else:
        forms = DecisionForms()
    context = {
        'forms': forms
    }
    return render(request, 'dc.html', context=context)

def decision_list(request):
    return render(request, 'dl.html')

def delete_decision(request, pk):
    decision = get_object_or_404(Decision, pk=pk)
    
    if request.method == 'POST':
        decision.delete()
        return redirect('home')
    return redirect('home')

def decision_update(request, pk):
    decision = get_object_or_404(Decision, pk=pk)
    form = DecisionForms(request.POST or None, instance=decision)
    if form.is_valid():
        form.save()
        return redirect('decision_list')
    return render(request, 'du.html', {'form': form})


def decision_read(request, pk):
    item = Decision.objects.get(pk=pk)
    context = {
        "decision":item
    }
    return render(request, "read.html", context=context)

def decision_clear_all(request):
    Decision.objects.all().delete()
    return redirect('dl')