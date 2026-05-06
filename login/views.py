from django.shortcuts import render

# this shows the login page
def login_view(request):
    message = ""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        # simple check
        if username == "admin" and password == "1234":
            message = "Login successful!"
        else:
            message = "Wrong username or password"

    return render(request, "login/index.html", {"message": message})