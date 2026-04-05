from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Company, PreferredCompany

@login_required
def company_list(request):
    companies = Company.objects.all()
    preferred_ids = PreferredCompany.objects.filter(user=request.user).values_list('company_id', flat=True)
    
    context = {
        'companies': companies,
        'preferred_ids': list(preferred_ids)
    }
    return render(request, 'companies/company_list.html', context)

@login_required
def company_detail(request, id):
    company = get_object_or_404(Company, id=id)
    is_preferred = PreferredCompany.objects.filter(user=request.user, company=company).exists()
    
    context = {
        'company': company,
        'is_preferred': is_preferred
    }
    return render(request, 'companies/company_detail.html', context)

@login_required
def toggle_prefer(request, id):
    company = get_object_or_404(Company, id=id)
    if request.method == 'POST':
        pref, created = PreferredCompany.objects.get_or_create(user=request.user, company=company)
        if not created:
            pref.delete()
    return redirect('company_detail', id=id)
