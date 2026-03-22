from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def project_detail(request, project_id):
    return render(request, 'project.html', {'id': project_id})

def info(request):
    user_agent = request.META.get('HTTP_USER_AGENT', 'Unknown')
    ip = request.META.get('REMOTE_ADDR')
    
    content = f"""
        <h1>Техникалық ақпарат</h1>
        <p><b>IP-мекенжай:</b> {ip}</p>
        <p><b>Браузер мен ОС:</b> {user_agent}</p>
        <a href="/">Артқа қайту</a>
    """
    return HttpResponse(content)