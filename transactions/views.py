from django.shortcuts import render, redirect
from .models import Transaction
from django.contrib.auth.decorators import login_required
from .forms import TransactionForm
from datetime import datetime

@login_required
def add_transactions(request):
    form = TransactionForm(request.POST or None)
    if form.is_valid():
        trans = form.save(commit=False)
        trans.user = request.user
        trans.save()
        return redirect('dashboard')
    return render(request, 'transactions/add_transactions.html', {'form': form})

@login_required
def dashboard(request):
    transactions = Transaction.objects.filter(user=request.user)
    income = sum(t.amount for t in transactions if t.type == 'Income')
    expense = sum(t.amount for t in transactions if t.type == 'Expense')
    balance = income - expense
    return render(request, 'transactions/dashboard.html', {
        'transactions': transactions,
        'total_income': income,
        'total_expense': expense,
        'balance': balance
    })
