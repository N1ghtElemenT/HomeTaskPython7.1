import json
import datetime
import random
from django.http import (
    HttpRequest,
    HttpResponse,
    JsonResponse
)
from django.shortcuts import render
from .models import Contact, Post
from .forms import RegistrationForm
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def home(request: HttpRequest):
    if request.method == "GET":
        posts = Post.objects.all().order_by("-id")
        contacts = Contact.objects.all()
        content = {
            "data": posts,
            "contacts": contacts,
            "city": "Kyiv",
            "year": 2026,
            "streets": [
                "Khreshchatyk",
                "Shevchenka",
                "Lvivska"
            ]
        }
        return render(request, "home.html", content)

    elif request.method == "POST":
        body = json.loads(request.body)
        title = body.get("title")
        message = body.get("message")
        print(title)
        print(message)
        post = Post.objects.create(
            title=title,
            message=message
        )
        return JsonResponse({"id": post.id, "title": post.title, "message": post.message}, status=201)


def song_lyric(request: HttpRequest, language: str = "en") -> HttpResponse:
    translations = {
        "en": {
            "language_name": "English",
            "line": "Imagine all the people living life in peace."
        },
        "fr": {
            "language_name": "Français",
            "line": "Imaginez tous les gens vivant en paix."
        },
        "de": {
            "language_name": "Deutsch",
            "line": "Stell dir vor, alle Menschen lebten in Frieden."
        },
        "es": {
            "language_name": "Español",
            "line": "Imagina a toda la gente viviendo en paz."
        },
    }
    translation = translations.get(language, translations["en"])
    return render(request, "lyrics.html", {
        "language": language,
        "language_name": translation["language_name"],
        "line": translation["line"],
    })

@csrf_exempt
def delete_post(request: HttpRequest, post_id: int):
    if request.method == "DELETE":
        try:
            post = Post.objects.get(id=post_id)
            post.delete()
            return JsonResponse({"message": "Deleted successfully"}, status=200)
        except Post.DoesNotExist:
            return JsonResponse({"error": "Post not found"}, status=404)
    return JsonResponse({"error": "Invalid request"}, status=400)

def contacts(request: HttpRequest) -> HttpResponse:
    return render(request, "contacts.html")

def about(request: HttpRequest, id: int) -> HttpResponse:
    return render(request, "about.html", {"id": id})

def day(request: HttpRequest) -> HttpResponse:
    days = {
        0: "Monday",
        1: "Tuesday",
        2: "Wednesday",
        3: "Thursday",
        4: "Friday",
        5: "Saturday",
        6: "Sunday",
    }
    today_index = datetime.datetime.now().weekday()
    today_name = days[today_index]
    return render(request, "day.html", {"day": today_name})

def quote(request: HttpRequest) -> HttpResponse:
    quotes = [
        "I think, therefore I am.",
        "Life is not a matter of holding good cards, but of playing a poor hand well.",
        "Goals transform a random walk into a chase.",
        "The only normal people you know are the ones you don't know very well.",
        "Eagles may soar, but weasels don't get sucked into jet engines.",
        "Do not wait to strike till the iron is hot; but make it hot by striking.",
    ]
    random_quote = random.choice(quotes)
    return render(request, "quote.html", {"quote": random_quote})


def current_datetime(request: HttpRequest) -> HttpResponse:
    now = datetime.datetime.now()
    return render(request, "current_datetime.html", {
        "current_date": now.strftime("%Y-%m-%d"),
        "current_time": now.strftime("%H:%M:%S"),
        "current_datetime": now.strftime("%Y-%m-%d %H:%M:%S"),
    })


def register(request: HttpRequest) -> HttpResponse:
    registered = False
    result = None
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registered = True
            cleaned = form.cleaned_data
            result = {
                'first_name': cleaned['first_name'],
                'last_name': cleaned['last_name'],
                'age': cleaned['age'],
                'email': cleaned['email'],
                'gender_display': dict(form.fields['gender'].choices)[cleaned['gender']],
                'address': cleaned['address'],
                'subscribe_display': 'Так' if cleaned['subscribe'] else 'Ні',
            }
        else:
            result = None
    else:
        form = RegistrationForm()

    return render(request, "register.html", {
        'form': form,
        'registered': registered,
        'result': result,
    })


def multiplication_table(request: HttpRequest) -> HttpResponse:
    columns = list(range(1, 11))
    table = [
        [
            {"multiplier": i, "multiplicand": j, "product": i * j}
            for j in columns
        ]
        for i in columns
    ]
    return render(request, "multiplication_table.html", {"columns": columns, "table": table})


def programmer_day(request: HttpRequest) -> HttpResponse:
    today = datetime.date.today()
    year = today.year
    programmer_day_date = datetime.date(year, 1, 1) + datetime.timedelta(days=255)
    weekdays = [
        "Понеділок",
        "Вівторок",
        "Середа",
        "Четвер",
        "П'ятниця",
        "Субота",
        "Неділя",
    ]
    return render(request, "programmer_day.html", {
        "year": year,
        "programmer_date": programmer_day_date.strftime("%Y-%m-%d"),
        "programmer_weekday": weekdays[programmer_day_date.weekday()],
    })