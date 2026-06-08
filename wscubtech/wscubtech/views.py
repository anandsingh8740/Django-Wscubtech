import re

from django.core import paginator # pagination purpose.
from django.http import HttpResponse, HttpResponseRedirect   # Give Response on the browser and for redirect the page.
from django.shortcuts import render,redirect  # to render the html file. and for redirect the page.
from .forms import usersForm  # import the usersForm class from forms.py file.
from service.models import Service  # import Service class from models.py file.
from contactenquiry.models import contactEnquiry
from news.models import News # import News class from models.py file.
from django.core.paginator import Paginator  # for pagination purpose.
from django.core.mail import send_mail  # for sending email.
from django.core.mail import send_mail, EmailMultiAlternatives # for sending email.

def homePage(request):

    subject = 'Testing Mail',
    from_email = 'mailws1990@gmail.com'
    msg= '<p> Welcome to <b>Wscubetech</b> </p>'
    to='pradeeprai.wscube@gmail.com'
    msg=EmailMultiAlternatives(subject, 'msg', from_email, [to]) # create email object
    msg.content_subtype='html' # set the content type to html
    msg.send() # send the email

    send_mail(
        'Testing Mail', #'Subject here',
        'Here is the message.',
        'mailws1990@gmail.com', #'from@example.com',
        ['pradeeprai.wecube@gmail.com'], #['to@example.com'],
        fail_silently=False,
    )

    #servicesData = Service.objects.all()  # fetch all the data from Service model table.
    #servicesData = Service.objects.all().order_by('service_title')  # fetch all the data from Service model table and order by service_title field in ascending order.
    # servicesData = Service.objects.all().order_by('-service_title') # fetch all the data from Service model table and order by service_title field in descending order.  
    # Set the Limit on number of records fetch from the table.
    newsData = News.objects.all()
    servicesData = Service.objects.all().order_by('-service_title')[2:5] 
    #servicesData = Service.objects.all().order_by('-service_title')[:3]  # fetch top 3 records from Service model table and order by service_title field in descending order.
    # for a in servicesData:
    #     print(a.service_icon)
    # print(services)

    data ={
        # 'title': 'Home New',  # for changing the chrome page page name
        # 'bdata' : 'Welcome to Wscubetech',
        # 'clist' : ['PHP', 'Java', 'Django'],
        # 'numbers': [10, 20, 30, 40, 50],
        # 'student_details' :[
        #     {'name': 'pradeep', 'phone': 9269698122},
        #     {'name' : 'testing', 'phone':9269698123}
        # ]

        'servicesData': servicesData,  # sending the data to html file through dictionary variable.
        'newsData': newsData
    }
    return render(request, "index.html", data)  #here call the html file with render function.

def newsDetails(request, slug):
    print(slug)
    newsDeatils = News.objects.get(news_slug=slug)
    data ={
        'newsDetails': newsDeatils
    }
    return render(request, "newsdetails.html", data)

def newsDetailsDefault(request):
    """
    Fallback handler for /newsdeatails/ without slug.
    Renders the latest news item if available, otherwise renders the template with no data.
    """
    newsobj = News.objects.order_by('-id').first()
    if newsobj:
        data = {'newsDetails': newsobj}
    else:
        data = {'newsDetails': None}
    return render(request, "newsdetails.html", data)

def submitform(request):
    try:
        if request.method == 'POST':
            n1 = int(request.POST.get('num1'))  # 10
            n2 = int(request.POST.get('num2'))  #20

            finalans = n1 + n2
            data = {
                'n1': n1,
                'n2': n2,
                'output': finalans
            }
            url = "/about-us/?output={}".format(finalans)

            return HttpResponse(finalans) # after clicking the submit button it will redirect to about us page with output value.
    except:
        pass

   # return HttpResponse(request)

def aboutUs(request):
    # ensure `output` is always defined
    output = None
    if request.method == "GET":
        output = request.GET.get('output')
    return render(request, "aboutus.html", {'output': output})
    #return HttpResponse("<b>Welcame to Wscubetech")

# below line when I run the file then it will show empty data because aboutus.html file data is not present. and trainer also create this file by own.
# aboutus.html
# return render(request, "aboutus.html") # not present aboutus.html file then it will show error. because trainer also create own aboutus.html file and I can't see that file data.

def services(request):
    # __icontains -> it will ignore the case sensitivity.
    # servicesData = Service.objects.all().order_by('-service_title')  # fetch all the data from Service model table and order by service_title field in descending order.
    # Ensure a stable ordering for pagination to avoid UnorderedObjectListWarning
    #ServiceData = Service.objects.all().order_by('id')
    ServiceData = Service.objects.all()
    # if request.method == "GET":
    #     st = request.GET.get('servicename')
    #     if st != None:
    #         ServicesData = Service.objects.filter(service_title__icontains=st)

    #paginator = Paginator(ServiceData, 6)  # 6 records per page
    paginator = Paginator(ServiceData, 2)
    page_number = request.GET.get('page') # get the page number from url
    ServiceDatafinal = paginator.get_page(page_number)  # fetch the records of that page number
    totalpage = ServiceDatafinal.paginator.num_pages
    data={
        #'serviceData' : ServicesData
        'serviceData' : ServiceDatafinal,
        'lastpage' : totalpage,
        'totalPagelist' :[n+1 for n in range(totalpage)]
    }
    return render(request, "services.html", data) # data is not present in services.html file.

def contact(request):
    return render(request, "contact.html") 

def saveEnquiry(request):
    n =''
    if request.method =="POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        website = request.POST.get('website')
        message = request.POST.get('message')
        en = contactEnquiry(name=name, email=email, phone=phone, websiteLink=website, message=message)
        en.save()
        n ='Data Inserted'
    return render(request, "contact.html", {'n':n}) 

def Course(request):
    return HttpResponse("Welcame to Wscubetech1")

def courseDetails(request, courseid):
    return HttpResponse(courseid)
# we get the value using function inside request parameter.
def calculator(request):
    c=''
    try:
        if request.method =="POST":
            # eval -> it will take int,float value also.
            n1 = eval(request.POST.get('num1'))
            n2 = eval(request.POST.get('num2'))
            opr = request.POST.get('opr')
            if opr =="+":
                c = n1+n2
            elif opr =="-":
                c= n1-n2
            elif opr =="*":
                c=n1*n2
            elif opr =="/":
                c=n1/n2    
    
    except:
        c = "Invalid opr......."
    print(c)
    return render(request, "calculator.html", {'c':c})

def saveevenodd(request):
    c=''
    if request.method =="POST":
        if request.POST.get('num1')=='':
            return render(request, "evenodd.html", {'error': 'True'})
    
        n= eval(request.POST.get('num1'))
        if n%2==0:
            c="Even Number"
        else:
            c="Odd Number"

    return render(request, "evenodd.html", {'c':c})
def marksheet(request):
    if request.method =="POST":
        s1= eval(request.POST.get('subject1'))
        s2= eval(request.POST.get('subject2'))
        s3= eval(request.POST.get('subject3'))
        s4= eval(request.POST.get('subject4'))
        s5= eval(request.POST.get('subject5'))
        t= s1 + s2 + s3 + s4 + s5
        print(t)
        p= t*100/500
        if p>=60:
            d = 'First Div'
        elif p>=48:
            d = 'Second Div'
        elif p>=35:
            d = 'Third Div'
        else:
            d = 'Fail'

        data={
            'total': t,
            'per': p,
            'div': d
        }

    return render(request, "marksheet.html", data)
    return render(request, "marksheet.html")
def(request):
    finalans =0
    fn = usersForm()  # create object of usersForm class.
    data={'form':fn}     
    # Using this method we can get data from the url or on the url.
    try:
        ##if request.method == 'GET':
#         # n1 = int(request.GET['num1'])
#         # n2 = int(request.GET['num2'])
# ############## same above two lines in above two lines ##########
# # num1 and num2 are the name attribute in the input type in the userform.html file.
#         n1 = int(request.GET.get('num1'))  # 10
#         n2 = int(request.GET.get('num2'))  #20
#         # print(n1+n2)               # after clicking the submit button then it will show 30 because these are string type value.
#         finalans = n1 + n2

# for value assign through POST method
    # try:
        if request.method == 'POST':
            n1 = int(request.POST.get('num1'))  # 10
            n2 = int(request.POST.get('num2'))  #20
        # print(n1+n2)               # after clicking the submit button then it will show 30 because these are string type value.
            finalans = n1+n2
            data={
                # 'n1': n1,
                # 'n2': n2,
                'form':fn,
                'output':finalans
            }
            url="/about-us/?output={}".format(finalans)
            # return HttpResponseRedirect('/about-us')  # after clicking the submit button it will redirect to home page.
            #return HttpResponseRedirect(url)  # after clicking the submit button it will redirect to about us page with output value.
            return redirect('about')  # after clicking the submit button it will redirect to about us page with output value.
    except:
        pass
    #return render(request, "userform.html") # we will use render function to call the html file.    
    # here ans is the variable name and finalans is the value.
    #  return render(request,"userform.html", {'output':finalans})
    return render(request,"userform.html", data)


  
