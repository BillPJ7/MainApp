from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from .DataJobsMultiply import DataJobsMultiply
from .DataJobsJugAct import DataJobsJugAct

def index(request):
    if request.method == "POST":
        returninfo = request.POST['ReturnInfo']
        if returninfo == 'multiply':
            status = DataJobsMultiply.GetStatus()
            if(status == 'Live' or status == 'Done'):
                status = 'None' 
            context = {'status': 'Off'}
            return render(request, 'mainapp/multiply/multiply.html', context)
        if returninfo == 'songqueue':
            return render(request, 'mainapp/songqueue/songqueue.html')
        if returninfo == 'jugact':
            status = DataJobsJugAct.GetStatus()
            if status[0] == 'off':
                return render(request, 'mainapp/jugact/noact.html')
            if status[0]  == 'open':
                context = DataJobsJugAct.GetContext(status[1], False)
                return render(request, 'mainapp/jugact/jugact.html', context)
            if status[0] == 'preview':
                context = DataJobsJugAct.GetContext(status[1], False)
                return render(request, 'mainapp/jugact/preview.html', context)
            if status[0] == 'person':
                return render(request, 'mainapp/jugact/person.html')
            if status[0] == 'locked':
                return render(request, 'mainapp/jugact/nicetry.html')
        if returninfo == 'android':
            return render(request, 'mainapp/android/index.html')
    return render(request, 'mainapp/index.html')