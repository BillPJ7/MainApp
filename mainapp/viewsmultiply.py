from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from .DataJobsMultiply import DataJobsMultiply

def multiply(request):
    if request.method == "POST":
       # name = request.POST['Name']
        
        status = DataJobsMultiply.GetStatus()
     #   context = {'name': name, 'status': status}
        if 'btnStart' in request.POST:
            name = request.POST['Name']
         #   DataJobs.UpdateStatus('Live')
          #  status = 'Live'
            if status == 'Live':
                id = DataJobsMultiply.AddPlayer(name)
                context = {'status': status, 'PersonID': id}
                return render(request, 'mainapp/multiply/multiply.html', context)
            context = {'status': status, 'PersonID': 0, 'name': name}
            return render(request, 'mainapp/multiply/multiply.html', context)
        if 'btnResult' in request.POST:
            id = request.POST['ID']
            if status == 'Done':
                winnersYou = DataJobsMultiply.GetWinners(id)
                context = {'winnersYou': winnersYou}
                return render(request, 'mainapp/multiply/results.html', context)
            else: 
              #  seconds = float(request.POST['Seconds'])
                
              #  if seconds > 0:
                #    wrongs = request.POST['Wrongs']
                #    DataJobs.UpdatePlayer(id, wrongs, seconds)
                status = 'Wait'
                context = {'status': status, 'PersonID': id}
                return render(request, 'mainapp/multiply/multiply.html', context)
        if 'btnSubmit' in request.POST:
                seconds = float(request.POST['Seconds'])
                id = request.POST['ID']
                if seconds > 0:
                    wrongs = request.POST['Wrongs']
                    DataJobsMultiply.UpdatePlayer(id, wrongs, seconds)
                status = 'Wait'
                context = {'status': status, 'PersonID': id}
                return render(request, 'mainapp/multiply/multiply.html', context)
        if 'btnLaunch' in request.POST:
            return render(request, 'mainapp/multiply/launcher.html')
    status = DataJobsMultiply.GetStatus()
    if(status == 'Live' or status == 'Done'):
        status = 'None' 
    context = {'status': 'Off'}
    return render(request, 'mainapp/multiply/multiply.html', context)

def launcher(request):
    if request.method == "POST":
        if 'btnLaunch' in request.POST:
            DataJobsMultiply.UpdateStatus('Live')
        if 'btnReveal' in request.POST:
            DataJobsMultiply.UpdateStatus('Done')
            DataJobsMultiply.UpdateWinners()
            winnersYou = DataJobsMultiply.GetWinners(0)
            print(winnersYou)
            context = {'winnersYou': winnersYou}
            return render(request, 'mainapp/multiply/results.html', context)
        if 'btnLock' in request.POST:
            DataJobsMultiply.UpdateStatus('Off')
            DataJobsMultiply.DeletePlayers()
    return render(request, 'mainapp/multiply/launcher.html')

def results(request):
    if request.method == "POST":
        return render(request, 'mainapp/multiply/results.html')
    return render(request, 'mainapp/multiply/results.html')
