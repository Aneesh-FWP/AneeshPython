from django.shortcuts import render
from app3.forms import inputforms
def home(request):
    if request.method == "POST":
        form1 = inputforms(request.POST)
        if form1.is_valid():
            data = form1.cleaned_data
            n1 = data.get("input1")
            n2 = data.get("input2")
            result = calc1(n1, n2)
            return render(request,'app3/index.html',{'param1': result[0], 'param2':result[1], 'param3':result[2]})
    else:
        form1 = inputforms()
    return render(request, "app3/index.html", {'form':form1})

def calc1(n1, n2):
    list1 = []
    list2 = []
    list3 = []
    for i in range(n1, n2+1, 1):
        list1.append(i)
        list2.append(i*i)
        list3.append(i*i*i)
    return list1, list2, list3
