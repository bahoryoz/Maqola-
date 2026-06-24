from django.urls import path
from .views import MaqolaList, MaqolaDetail, BizHaqimizda, EskiBlog

urlpatterns = [
    path('', MaqolaList.as_view(), name='royxat'),

    # TODO (2.2-band): DetailView uchun path qo'shing. <int:pk> ishlatishni
    # unutmang, aks holda Django qaysi maqolani ko'rsatishni bilmaydi.
    # Misol uchun:
    # path('<int:pk>/', MaqolaDetail.as_view(), name='detail'),

    path('about/', BizHaqimizda.as_view(), name='about'),
    path('eski-blog/', EskiBlog.as_view()),
    path('<int:pk>/', MaqolaDetail.as_view(), name='detail'),

]
