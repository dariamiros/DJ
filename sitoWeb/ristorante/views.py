from django.shortcuts import render, redirect
from django.http import HttpRequest
from .models import Menu
from .forms import RegisterForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages



# Create your views here.
def ristorante(request):
    piatti = Menu.objects.all()
    return render(request, 'ristorante.html', {'piatti': piatti})
    

#Contattaci 
def contattaci(request):
    return render(request, 'contattaci.html')

#aggiungi prodotti al carrello
def aggiungi_al_carrello(request:HttpRequest, piatto_id):
    #tramite id recuperiamo i valori del piatto acquiatato
    piatto = Menu.objects.get(id=piatto_id)
    #attiva la sessione, avviando una lista con il nome carrello
    carrello= request.session.get('carrello',[])
    #salva tutte le info del piatto nelle chiavi del dizionario
    #append per aggiungerlo al carrello
    carrello.append(
        {
            'id': piatto.id,
            'immagine': piatto.immagine.url,
            'name': piatto.name,
            'price': piatto.price
        }
    )

    #aggiorna la session con i valori inseriti nella lista carrello
    request.session['carrello'] = carrello
    # salva la sessione appena creata
    request.session.modified = True
    # crea il messaggio di successo se non si sono verificati error
    messages.success(request, f"{piatto.name} aggiunto con successo")
    #ritorna alla home 
    return redirect('home')

#bottone ordina
def visualizza_carrello(request: HttpRequest):
    # estrae tutti i piatti dalla sessione carrello
    carrello= request.session.get('carrello',[])
    #somma tutti i prezzi dei piatti creano il totale
    totale = sum(piatto['price'] for piatto in carrello)

    return render(request, 'ordini.html',{'carrello':carrello, 'totale':totale})

# pagina PAGA
def paga(request:HttpRequest):
    # controlla se nella sessione esiste il carrello
    if 'carrello' in request.session:
        # elmina il carrello
        del request.session['carrello']
        messages.success(request, "Grezie per averci selto, acquisto avvenuto con successo\nIl tuo carrello è vuoto ")

        return redirect('home')

#----Login Register Logout

def register(request: HttpRequest):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        email = request.POST.get('email')

        if User.objects.filter(email=email).exists():
            form.add_error('email', 'Email già presente')
        elif form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        # GET-запрос → создаём пустую форму
        form = RegisterForm()

    # Возврат формы на страницу в любом случае
    return render(request, 'register.html', {'form': form})

            
        #se si verificano errori nella tabella RegisterForm(request.POST)
        #vengo salvati nall'oggetto form e verranno visualizzati
    
    
def user_login(request:HttpRequest):

        if request.method =='POST':

            username =request.POST.get('username')
            password = request.POST.get('password')
            
    #verifica se l'utente esiste
     #se l'utente esiste effettua il login()
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            else:
                
                 #genera un messaggio di errore
                messages.error(request, "Username o Password Errati")

        return render(request, 'login.html')

def user_logout(request):
    logout(request)
    return redirect('home')              
