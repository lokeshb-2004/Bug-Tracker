from django.shortcuts import render,redirect
from defects.models import defectsdetails, defect_screen,tester
from defects.form import editdetails,addform
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
# Create your views here

@login_required(login_url='login')
def defects_list(request):
    defects=defectsdetails.objects.all()
    Pagina=Paginator(defects,5)
    page_num=request.GET.get('page')
    defects=Pagina.get_page(page_num)

    user=request.user
    show_button=False
    try:
        tester_instance=tester.objects.get(test_name=user)
        if tester_instance.is_admin:
            show_button=True
    except tester.DoesNotExist:
        pass

    context = {
        'defects': defects,
        'show_button':show_button
    }
    return render(request, 'defects/defects_list.html', context)


@login_required(login_url='login')
def text(request,id=0):
    defects=defectsdetails.objects.get(id=id)
    defect_images = defect_screen.objects.filter(defect=defects)

    user=request.user
    show=False
    try:
        tester_instance=tester.objects.get(test_name=user)
        if tester_instance.is_admin:
            show=True
    except tester.DoesNotExist:
        pass

    context = {
        'defects': defects,
        'defects1': defect_images,
        'show':show
    }
    return render(request, 'defects/text.html',context)


@login_required(login_url='login')
def edit(request, id=0):
    defect = defectsdetails.objects.get(id=id)
    if request.method == 'POST':
        form = editdetails(request.POST, instance=defect)
        if form.is_valid():
            form.save()
            return redirect('defects_list')  
    else:
        form = editdetails(instance=defect)
        return render(request, 'defects/edit.html', {'form': form})


# @login_required(login_url='login')
def adddetails(request):
    if request.method == 'POST':
        form =addform(request.POST)
        if form.is_valid():
            form.save()
            return redirect('defects_list')
    else:
        form=addform()
    return render(request,'defects/adddetails.html',{'form':form})

def filter(request):
    assigned_to_query = request.GET.get('assigned_to', '') 
    data = defectsdetails.objects.all()

    if assigned_to_query:
        data = data.filter(assigned_to__icontains=assigned_to_query)

    context = {
        'data': data,
        'assigned_to_query': assigned_to_query
    }
    return render(request, 'defects/filter.html', context)
