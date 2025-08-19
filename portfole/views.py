from django.shortcuts import render
from django.http import HttpResponse

def hello(request):
    return render(request, 'index.html')

# Bosh sahifa
def home_view(request):
    return render(request, 'boshsahifa.html')

# Men haqimda
def about_view(request):
    return render(request, 'about.html')

# Ko'nikmalar
def skills_view(request):
    return render(request, 'konikmalar.html')

# Loyihalar
def projects_view(request):
    return render(request, 'loyihalarim.html')

# Bog'lanish
# def contact_view(request):
#     return render(request, 'contac.html')


from django.shortcuts import render
from django.core.mail import send_mail
from .forms import ContactForm

def contact_view(request):
    msg = None  

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            message = form.cleaned_data["message"]

            try:
                send_mail(
                    subject=f"Yangi murojaat: {name}",  # Email sarlavhasi
                    message=f"Ism: {name}\nEmail: {email}\nXabar: {message}",  # Xabar matni
                    from_email=None,  # settings.py dagi DEFAULT_FROM_EMAIL ishlatiladi
                    recipient_list=["xojanazarovasilbek@gmail.com"],  # Qabul qiluvchi email
                )
                msg = "✅ Xabar mufaqiyatli yuborildi!"
            except Exception as e:
                msg = f"❌ Xatolik: {e}"
    else:
        form = ContactForm()

    return render(request, "contac.html", {"form": form, "msg": msg})
