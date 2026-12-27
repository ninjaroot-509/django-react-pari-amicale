from rest_framework import routers
from .api import *
from django.urls import path
from django.urls import re_path
from django.views.decorators.csrf import csrf_exempt
from .views import *
router = routers.DefaultRouter() 
router.register('wallet-transaction', WalletTransactionViewSet, 'wallet_transaction' )

urlpatterns = [
    re_path(r'^profile/$', ProfileUpdateView.as_view()),
    re_path(r'^depot/$', WalletFormView.as_view()),
    re_path(r'^retrait/$', RetraitView.as_view()),
    re_path(r'^wallet/$', WalletView.as_view()),
    re_path(r'^games/$', GameView.as_view()),
    re_path(r'^game-details/$', GameDetailsView.as_view()),
    re_path(r'^bets/$', BetView.as_view()),
    re_path(r'^users/$', UserListView.as_view()),
    re_path(r'^friends/$', FriendListView.as_view()),
    re_path(r'^demandereculist/$', DemandeReceiveView.as_view()),
    re_path(r'^demandesentlist/$', DemandeSentView.as_view()),
    re_path(r'^friends-actions/$', RequestFriendView.as_view()),
    re_path(r'^add-bet/$', AddBetView.as_view()),
    re_path(r'^delete-bet/$', DeleteBetView.as_view()),
    re_path(r'^mybets/$', MyBetView.as_view()),
    re_path(r'^myoldbets/$', MyOldBetView.as_view()),
    re_path(r'^myactivebets/$', MyActiveBetView.as_view()),
    re_path(r'^accept-bet/$', AcceptBetView.as_view()),
    path('trasaction/success/', MoncashView.as_view()),
]

urlpatterns += router.urls

