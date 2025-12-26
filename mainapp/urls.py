from django.urls import path
from . import views, viewsmultiply, viewssongqueue, viewsjugact, viewsandroid

urlpatterns = [
    path('', views.index, name='index'),
    path('multiply/', viewsmultiply.multiply, name='multiply'),
    path('launcher/', viewsmultiply.launcher, name='launcher'),
    path('results/', viewsmultiply.results, name='results'),
    path('songqueue/', viewssongqueue.songqueue, name='songqueue'),
    path('songs/', viewssongqueue.songs, name='songs'),
    path('addsongs/', viewssongqueue.addsongs, name='addsongs'),
    path('jugact/', viewsjugact.jugact, name='jugact'),
    path('noact/', viewsjugact.noact, name='noact'),
    path('acts/', viewsjugact.acts, name='acts'),
    path('addact/', viewsjugact.addact, name='addact'),
    path('confirm/', viewsjugact.confirm, name='confirm'),
    path('result/', viewsjugact.result, name='result'),
    path('nicetry/', viewsjugact.nicetry, name='nicetry'),
    path('preview/', viewsjugact.preview, name='preview'),
    path('person/', viewsjugact.person, name='person'),
    path('android/', viewsandroid.android, name='android'),
]