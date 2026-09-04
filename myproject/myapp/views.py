from django.http import HttpResponse
from django.shortcuts import render

# Logics of 2 diff pages

def index(request):
    return render(request, "index.html")

def home1(request):
    context = {
        "name": "Vanshika"
    }
    return render(request, "home.html" , context)

def filter(request):
    context = {
        "name" : "Minha",
        "age" : 20,
        "course" : "CSE",
        "city" : "",
        "hobbies" : ["Reading", "Travelling", "Coding"]
    }
    return render(request, "filter.html", context)

def hello(request):
    return HttpResponse("Hello World!")

def about(request):
    return HttpResponse("This is the about page.")

def home(request):
    name = "Vanshika"
    return HttpResponse(f"Hello {name}")

def task(request):
    marks = 56 
    if marks>=80:
        return HttpResponse("Excellent")
    if marks>=60:
        return HttpResponse("Good")
    if marks>=40:
        return HttpResponse("Average")

    return HttpResponse("Very Bad ")

def task2(request):
    items = {
        'pizza': 'Pizza costs 500',
        'burger': 'Burger costs 100',
        'noodles': 'Noodles costs 300'
    }

    response = ""

    for item in items:
        response += f"{item}: {items[item]}<br>"

    return HttpResponse(response)

def greet(request, name):
    return HttpResponse(f"Welcome {name}!")

items = {
    'pizza' : {'name' : 'Pizza', 'price' : 500},
    'burger' : {'name' : 'Burger', 'price' : 100},
    'noodles' : {'name' : 'Noodles', 'price' : 40}
}

def menu(request, item):
    if item in items:
        item_info = items[item]
        return HttpResponse(f"{item_info['name']} costs {item_info['price']}")
    else:
        return HttpResponse("Item not found.")

def recipe(request):
    food = request.GET.get("food")

    if not food:
        return HttpResponse(
            "Food is missing",
            status = 400
        )

    return HttpResponse(
        f"Recipe is available for {food}"
    )

def recipe1(request):
    food = request.GET.get("food")
    city = request.GET.get("city")
    type = request.GET.get("type")

    if not food:
        return HttpResponse(
            "Food is missing",
            status = 400
        )

    if not city:
            return HttpResponse(
                "City is missing",
                status = 400
            )

    if not type:
            return HttpResponse(
                "Type is missing",
                status = 400
            )

    return HttpResponse(
    f"Searching ...<br>"
    f"Food = {food}<br>"
    f"City = {city}<br>"
    f"Type = {type}"
    )

def calculator(request):
    a = request.GET.get("a")
    b = request.GET.get("b")
    opr = request.GET.get("opr")


    if not a or not b:
        return HttpResponse(
            "Missing parameters",
            status = 400
        )

    if not opr:
        return HttpResponse(
            "Missing operator",
            status = 400
        )
    a = int(a)
    b = int(b)

    if opr == "+":
        result = a + b
    elif opr == "-":
        result = a - b
    elif opr == "*":
        result = a * b
    elif opr == "/":
        result = a / b
    else:
        return HttpResponse(
            "Invalid operator",
            status=400
        )

    return HttpResponse(
        f"Calculating ...<br>"
        f"a = {a}<br>"
        f"b = {b}<br>"
        f"Operator = {opr}<br>"
        f"Result = {result}"
    )


def user_profile(request, username):
    return HttpResponse(
        f'User Profile: {username}'
    )


    