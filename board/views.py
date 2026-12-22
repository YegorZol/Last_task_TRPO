from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.http import require_POST
from .forms import ApplicationForm, StatusForm
from .models import Company, Service, Employee, Application

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

def index(request):
    company = Company.objects.first()
    return render(request, 'board/index.html', {
        'page': 'index', 'company': company,
        'service_count': Service.objects.filter(company=company).count(),
        'employee_count': Employee.objects.filter(company=company).count(),
    })


def services(request):
    company = Company.objects.first()
    return render(request, 'board/services.html', {
        'page': 'services',
        'services': Service.objects.filter(company=company).order_by('pk'),
    })


def team(request):
    company = Company.objects.first()
    return render(request, 'board/team.html', {
        'page': 'team',
        'employees': Employee.objects.filter(company=company).order_by('pk'),
    })


def contacts(request):
    return render(request, 'board/contacts.html', {'page': 'contacts'})


def apply(request):
    form = ApplicationForm(request.POST if request.method == 'POST' else None, initial={'service': request.GET.get('service')})
    if request.method == 'POST' and form.is_valid():
        application = form.save()
        request.session['submitted_application'] = application.pk
        return redirect('apply')
    return render(request, 'board/apply.html', {'page': 'apply', 'form': form,
                  'submitted': request.session.pop('submitted_application', None)})


@staff_member_required
def applications(request):
    status = request.GET.get('status', '')
    rows = Application.objects.select_related('service').order_by('-created_at', '-pk')
    if status in Application.Status.values:
        rows = rows.filter(status=status)
    return render(request, 'board/applications.html', {'page': 'applications', 'rows': rows,
                  'selected': status, 'statuses': Application.Status.choices})


@staff_member_required
@require_POST
def update_application(request, pk):
    application = get_object_or_404(Application, pk=pk)
    if request.POST.get('action') == 'delete':
        application.delete()
    else:
        form = StatusForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
    return redirect('applications')


@csrf_exempt
def create_application(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Нужен POST'}, status=405)

    if request.content_type != 'application/json':
        return JsonResponse({'error': 'Нужен JSON'}, status=415)

    try:
        data = json.loads(request.body)
    except ValueError:
        return JsonResponse({'error': 'Ошибка JSON'}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({'error': 'Нужен объект JSON'}, status=400)

    form = ApplicationForm(data)

    if form.is_valid():
        application = form.save()

        return JsonResponse({
            'id': application.id,
            'message': 'Заявка создана'
        }, status=201)

    return JsonResponse({'errors': form.errors}, status=400)

# Добавилась новая функцию, которая с помощью декоратора способна принимать запросы
# Также добавлены новые импорты, которые позволяют работать с форматом json