from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.conf import settings
from django.core.files.storage import FileSystemStorage
import mimetypes
import os
from django.utils.encoding import smart_str
from django.http import HttpResponse
from wsgiref.util import FileWrapper

def download(request,app_dir,apk_name):
    try:
        file_path = os.path.join(settings.MEDIA_ROOT+app_dir,apk_name)
        print(file_path)
        file_wrapper = FileWrapper(open(file_path,'rb'))
        file_mimetype = mimetypes.guess_type(file_path)
        response = HttpResponse(file_wrapper, content_type=file_mimetype )
        response['X-Sendfile'] = file_path
        response['Content-Length'] = os.stat(file_path).st_size
        response['Content-Disposition'] = 'attachment; filename=%s' % smart_str(apk_name) 
        return response
       
    except Exception as e:
        print(e)
        
def android(request):
    if request.method == "POST":
        if 'btnGuitar' in request.POST:
            return download(request,'/Guitar/','guitar.apk')
        if 'btnBoxInventory' in request.POST:
            return download(request,'/BoxInventory/','BoxInventory.apk')
        if 'btnMultiply' in request.POST:
            print('hey')
            return download(request,'/Multiply/','multiply.apk')
        if 'btnMandarin' in request.POST:
            return download(request,'/Mandarin/','15.apk')
        if 'btnMandarinBig' in request.POST:
            return download(request,'/MandarinBig/','app-release.apk')
    else:
        return render(request, 'mainapp/android/index.html') 