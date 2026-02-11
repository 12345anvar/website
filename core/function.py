from django.http import HttpResponse

def empty_site(request):
    return HttpResponse("")

def about_myself(request):
    return HttpResponse("""
    My name: Anvar <br>
    Surname: Axmadjonov <br>
    Age: 18 <br>
    Date of Birth: 5th October, 2007 <br>
    Comes from: Uzbekistan <br>
    Hobby: Spend time with friends <br>
    """)