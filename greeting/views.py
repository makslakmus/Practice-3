from django.shortcuts import render
from .models import Person


def home(request):
    name = ""
    error = ""

    if request.method == "POST":
        name = request.POST.get("name", "").strip()

        if not name:
            error = "Введите ваше имя."
        elif len(name) > 100:
            error = "Имя слишком длинное."
        else:
            Person.objects.create(name=name)

    return render(request, "index.html", {
        "name": name,
        "error": error,
    })
