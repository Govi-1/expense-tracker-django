from django.shortcuts import render, redirect
from .models import Income, Expense
from .forms import IncomeForm, ExpenseForm
from collections import defaultdict


def dashboard(request):
    if request.method == "POST":
        income_form = IncomeForm(request.POST)
        expense_form = ExpenseForm(request.POST)

        if "add_income" in request.POST:
            if income_form.is_valid():
                income_form.save()
                return redirect('dashboard')

        if "add_expense" in request.POST:
            if expense_form.is_valid():
                expense_form.save()
                return redirect('dashboard')
    

    income_form = IncomeForm()
    expense_form = ExpenseForm()

    incomes = Income.objects.all()
    expenses = Expense.objects.all()
    

    total_income = sum(i.amount for i in incomes)
    total_expense = sum(e.amount for e in expenses)
    balance = total_income - total_expense

    category_totals = defaultdict(float)

    for expense in expenses:
        category_totals[expense.category.name] += float(expense.amount)

    chart_labels = list(category_totals.keys())
    chart_data = list(category_totals.values())

    context = {
    "income": total_income,
    "expense": total_expense,
    "balance": balance,
    "income_form": income_form,
    "expense_form": expense_form,
    "incomes": incomes,
    "expenses": expenses,
    "chart_labels": chart_labels,
    "chart_data": chart_data
}

    return render(request, "dashboard.html", context)

def delete_income(request, id):
    income = Income.objects.get(id=id)
    income.delete()
    return redirect('dashboard')


def delete_expense(request, id):
    expense = Expense.objects.get(id=id)
    expense.delete()
    return redirect('dashboard')
