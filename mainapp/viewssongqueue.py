from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from .DataJobsSongQueue import DataJobsSongQueue
import json

def songqueue(request):
    if request.method == "POST":
        userName = request.POST['UName']
        password = request.POST['Pwd']
        newUser = 'btnNewUser' in request.POST
        existingUser = 'btnExistingUser' in request.POST
        existingCred = DataJobsSongQueue.UserNameAndPassword(userName, password)
        print(existingUser)
        print(existingCred)
        if (newUser and not existingCred) or (existingUser and existingCred):
            songs = []
            if newUser:
                artistID = DataJobsSongQueue.AddArtist(userName, password)
            else: 
                artistID = DataJobsSongQueue.GetArtistID(userName, password)
                songs = DataJobsSongQueue.GetSongs(artistID)
            songs = json.dumps(songs)
            context = {"songs": songs, "artistid": artistID}
            return render(request, 'mainapp/songqueue/songs.html', context)
        if (existingUser and not existingCred):
            context = {"msg": 'change'}
        else:
            context = {"msg": 'nochange'}  
        return render(request, 'mainapp/songqueue/songqueue.html', context)
    context = {"msg": 'nochange'}
    return render(request, 'mainapp/songqueue/songqueue.html', context)

def songs(request):
    if request.method == "POST":
        artistID = request.POST['ArtistID']
        submitFunction = request.POST['SubmitFunction']
        if submitFunction == 'Change':
            context = {"msg": 'change'}
            return render(request, 'mainapp/songqueue/songqueue.html', context)
        if submitFunction == 'Add':
            context = {"artistid": artistID}
            return render(request, 'mainapp/songqueue/addsongs.html', context)
        if submitFunction == 'Delete':
            songID = request.POST['Delete']
            DataJobsSongQueue.DeleteSong(artistID, songID)
        songs = json.dumps(DataJobsSongQueue.GetSongs(artistID))
        if submitFunction == 'Delete':
            DataJobsSongQueue.UndoPlayed(artistID)
        context = {"songs": songs, "artistid": artistID, "msg": 'nochange'}   
        return render(request, 'mainapp/songqueue/songs.html', context)
    return render(request, 'mainapp/songqueue/songs.html')

def addsongs(request):
    if request.method == "POST":
        artistID = request.POST['ArtistID']
       # print('artistID')
       # print(artistID)
        DataJobsSongQueue.AddSongs(artistID, json.loads(request.POST['ReturnInfo']))
        songs = DataJobsSongQueue.GetSongs(artistID)
        DataJobsSongQueue.UndoPlayed(artistID)
        songs = json.dumps(songs)
        context = {"songs": songs, "artistid": artistID, "msg": 'nochange'}
        return render(request, 'mainapp/songqueue/songs.html', context, False)
    return render(request, 'mainapp/songqueue/addsongs.html')
