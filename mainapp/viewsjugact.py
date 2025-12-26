from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from .DataJobsJugAct import DataJobsJugAct

from django.core.files.storage import FileSystemStorage
from .forms import ImageForm

#import cv2

def jugact(request):
    if request.method == "POST":
        actID = request.POST['ActID']
        if 'btnPreview' in request.POST:
            context = DataJobsJugAct.GetContext(actID, False)
            return render(request, 'mainapp/jugact/preview.html', context)
        if 'btnLock' in request.POST:
            DataJobsJugAct.UpdateStatus(actID, 'locked')
            context = DataJobsJugAct.GetContext(actID, True) # we know it's the performer
            return render(request, 'mainapp/jugact/jugact.html', context)
        if 'btnQuit' in request.POST:
            DataJobsJugAct.ResetDatabase()
            return render(request, 'mainapp/jugact/noact.html')
        performer = request.POST['Performer']
        status = DataJobsJugAct.GetStatus()
        if status[0] == 'locked' and performer == 'False':
            return render(request, 'mainapp/jugact/nicetry.html')
        name = request.POST['Name']
        playerID = DataJobsJugAct.AddPlayer(name, performer)
        routines = DataJobsJugAct.GetRoutines(actID)
        routinesDrops = []
        for rCnt, r in enumerate(routines):
            drops = request.POST['R' + str(rCnt + 1)]
            routine = DataJobsJugAct.GetRoutine(actID, rCnt + 1)
            DataJobsJugAct.AddEntry(playerID, routine[0], drops)
            routinesDrops.append((routine[1], drops))
        if performer == 'True':
            DataJobsJugAct.UpdateStatus(actID, 'done')
            winners = DataJobsJugAct.GetWinners(actID, playerID)
            context = {'winners': winners, 'performer': True}
            return render(request, 'mainapp/jugact/result.html', context)
        context = {'actID': actID, 'playerID': playerID, 'performer': performer, 'routinesDrops': routinesDrops}
        return render(request, 'mainapp/jugact/confirm.html', context)
    return render(request, 'mainapp/jugact/jugact.html')

def acts(request):
    if request.method == "POST":
        try:
            actID = int(request.POST['Act'])
        except:
            actID = -1
        if 'btnAddAct' in request.POST:
            name = ''
            context = {'addEdit': 'Add', 'actID': -1}
            return render(request, 'mainapp/jugact/addact.html', context)
        if(actID > -1):
            if 'btnEditAct' in request.POST:
                name = DataJobsJugAct.GetActName(actID)
                routines = DataJobsJugAct.GetRoutines(actID)
                context = {'addEdit': 'Edit', 'actID': actID, 'name': name, 'routines': routines}
                return render(request, 'mainapp/jugact/addact.html', context)
            context = DataJobsJugAct.GetContext(actID, True)
            if 'btnPreview' in request.POST:
                DataJobsJugAct.UpdateStatus(actID, 'preview')
                return render(request, 'mainapp/jugact/preview.html', context)
            if 'btnPhoto' in request.POST:
                DataJobsJugAct.UpdateStatus(actID, 'person')
                return render(request, 'mainapp/jugact/person.html')
            DataJobsJugAct.UpdateStatus(actID, 'open')
            return render(request, 'mainapp/jugact/jugact.html', context)
        else:
            return render(request, 'mainapp/jugact/acts.html')

def addact(request):
    if request.method == "POST":
        actName = request.POST['Name'].strip()
        routines = []
        for i in range(12):
            r = request.POST['R'+str(i+1)].strip()
            if len(r) > 0:
                routines.append(r)
        DataJobsJugAct.AddAct(actName, routines)
        acts = DataJobsJugAct.GetActs
        context = {'acts': acts}
        return render(request, 'mainapp/jugact/acts.html', context)

def confirm(request):
    if request.method == "POST":
        actID = request.POST['ActID']
        playerID = request.POST['PlayerID']
        status = DataJobsJugAct.GetStatus()
        if status[0] == 'done':
            winners = DataJobsJugAct.GetWinners(actID, playerID)
            context = {'winners': winners, 'performer': False}
            return render(request, 'mainapp/jugact/result.html', context)
        else: #no results yet
            routinesDrops = DataJobsJugAct.GetDrops(actID, playerID)
            if routinesDrops == 'bad':
                return render(request, 'mainapp/jugact/noact.html')
            context = {'actID': actID, 'playerID': playerID, 'routinesDrops': routinesDrops}
            return render(request, 'mainapp/jugact/confirm.html', context)

def result(request):
    if request.method == "POST":
        DataJobsJugAct.ResetDatabase()
        return render(request, 'mainapp/jugact/noact.html')

def noact(request):
    if request.method == "POST":
        if 'theForm' in request.POST:
            acts = DataJobsJugAct.GetActs
            context = {'acts': acts}
            return render(request, 'mainapp/jugact/acts.html', context)

def nicetry(request):
    if request.method == "POST":
        DataJobsJugAct.ResetDatabase()
        return render(request, 'mainapp/jugact/noact.html')

def preview(request):
    if request.method == "POST":
        if 'btnQuit' in request.POST:
            DataJobsJugAct.ResetDatabase()
            return render(request, 'mainapp/jugact/noact.html')
        actID = request.POST['ActID']
        context = DataJobsJugAct.GetContext(actID, False)
        return render(request, 'mainapp/jugact/jugact.html', context)

def person(request):
    """Process images uploaded by users"""
    if request.method == 'POST' and 'btnCamera' in request.POST:
        print('hjeere')
        dataURL = request.POST['dataURL']
        print(dataURL)
        return render(request, 'mainapp/jugact/person.html')        
    if request.method == 'POST' and request.FILES['upload']:
        upload = request.FILES['upload']
        fss = FileSystemStorage()
        file = fss.save(upload.name, upload)
        file_url = fss.url(file)
        print(file_url)
        return render(request, 'mainapp/jugact/person.html', {'file_url': file_url})
    return render(request, 'mainapp/jugact/person.html')