import os
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use Anti-Grain Geometry backend (no GUI, no Tkinter)

import matplotlib.pyplot as plt

from django.shortcuts import render
from django.conf import settings
from transactions.models import Transaction

def analytics_view(request):
    transactions = Transaction.objects.all().values('date', 'type', 'amount', 'category')
    df = pd.DataFrame(transactions)

    if df.empty:
        return render(request, 'analytics/charts.html', {
            'message': "No data available to generate charts."
        })

    # Ensure amount column is numeric
    df['amount'] = pd.to_numeric(df['amount'], errors='coerce')
    df = df.dropna(subset=['amount'])

    # PIE CHART: Income vs Expense
    pie_summary = df.groupby('type')['amount'].sum()

    # Check again if there's data after cleaning
    if pie_summary.empty:
        return render(request, 'analytics/charts.html', {
            'message': "Not enough data for plotting."
        })
    
    static_dir = settings.STATICFILES_DIRS[0]

    # Save Pie Chart
    pie_path = os.path.join(static_dir, 'charts','pie.png')
    os.makedirs(os.path.dirname(pie_path), exist_ok=True)

    plt.figure(figsize=(5, 5))
    pie_summary.plot(kind='pie', autopct='%1.1f%%', startangle=90)
    plt.title("Income vs Expense")
    plt.ylabel("")  # Hide y-label
    plt.savefig(pie_path)
    plt.close()

    # LINE CHART: Time-series of spending
    df['date'] = pd.to_datetime(df['date'])
    line_summary = df[df['type'] == 'Expense'].groupby('date')['amount'].sum()

    line_path = os.path.join(static_dir, 'charts', 'line.png')
    plt.figure(figsize=(6, 4))
    line_summary.plot(kind='line', marker='o')
    plt.title("Daily Expenses Over Time")
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(line_path)
    plt.close()

    context = {
        'pie_url': '/static/charts/pie.png',
        'line_url': '/static/charts/line.png',
    }
    return render(request, 'analytics/charts.html', context)
