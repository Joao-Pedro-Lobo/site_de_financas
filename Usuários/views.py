from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

def home(request):
    hora_atual = datetime.now().hour
    if 5 <= hora_atual < 12:
        saudacao = "Bom dia!"
    elif 12 <= hora_atual < 18:
        saudacao = "Boa tarde!"
    else:
        saudacao = "Boa noite!"
    return HttpResponse(f"{saudacao} Bem-vindo ao site de finanças!")