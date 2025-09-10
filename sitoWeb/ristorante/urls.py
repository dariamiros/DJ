from django.urls import path
from . import views
urlpatterns = [
    # pagina HOME
    path('', views.ristorante, name="home"),
    



# pagina Contattaci
path('contattaci/', views.contattaci, name="contattaci"),

# pagina Aggiungi al carrello
path("aggiungi_al_carrello/<int:piatto_id>", views.aggiungi_al_carrello, name="aggiungi_al_carrello"),
#pagina ordini con il metod visualizza carrello
path("visualizza_carrello", views.visualizza_carrello, name="visualizza_carrello"),
#pegina per pagare i prodotti
path("paga", views.paga, name="paga"),

# pagina Register 

path('register', views.register, name="register"),

#pagina Login

path('login', views.user_login, name='login'),

#path logout
path('logout', views.user_logout, name='logout'),

]
