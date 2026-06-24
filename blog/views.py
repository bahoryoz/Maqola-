from multiprocessing import context

from django.views.generic import ListView, DetailView, TemplateView, RedirectView

from .models import Maqola


class MaqolaList(ListView):
    """
    2.1-band: TODO
        model = Maqola
        template_name = 'blog/royxat.html'
        context_object_name = 'maqolalar'

    2.5-band va 2.6-band ham shu klassga qo'shiladi — pastdagi
    get_context_data() va get_queryset() metodlarini to'ldiring.
    """
    model=Maqola
    template_name = 'blog/royxat.html'
    context_object_name = 'maqolalar'


    def get_queryset(self):
        return Maqola.objects.filter(
            chop_etilgan=True
        ).order_by('-sana')




    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami']=self.get_queryset().count()
        context['sarlavha']= 'Barcha maqolalar'
        return context


class MaqolaDetail(DetailView):
    """
    2.2-band: TODO
        model = Maqola
        template_name = 'blog/detail.html'
        context_object_name = 'maqola'

    Django avtomatik <int:pk> bo'yicha bitta obyektni topib beradi —
    urls.py'da to'g'ri path yozilganiga ishonch hosil qiling.
    """
    model = Maqola
    template_name = 'blog/detail.html'
    context_object_name = 'maqola'


class BizHaqimizda(TemplateView):
    """2.3-band — bu tayyor, o'zgartirish shart emas."""
    template_name = 'blog/about.html'


class EskiBlog(RedirectView):
    """
    2.4-band — bu tayyor.
    /eski-blog/ manziliga kirgan foydalanuvchi 'royxat' nomli URL'ga
    yo'naltiriladi.
    """
    pattern_name = 'royxat'


# ======================================================================
# MISOL — faqat tushunish uchun ("Kitob" modeli asosida, ko'chirmang)
# ======================================================================
#
# class KitobList(ListView):
#     model = Kitob
#     template_name = 'blog/kitob_royxat.html'
#     context_object_name = 'kitoblar'
#
#     def get_queryset(self):
#         return Kitob.objects.filter(
#             nashr_qilingan=True
#         ).order_by('-qoshilgan_sana')
#
#     def get_context_data(self, **kwargs):
#         context = super().get_context_data(**kwargs)
#         context['jami'] = Kitob.objects.count()
#         context['sarlavha'] = 'Barcha kitoblar'
#         return context
#
#
# class KitobDetail(DetailView):
#     model = Kitob
#     template_name = 'blog/kitob_detail.html'
#     context_object_name = 'kitob'
