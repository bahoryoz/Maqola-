from django.db import models
from django.views import defaults


class Maqola(models.Model):
    """
    TODO (1-band): Quyidagi maydonlarni vazifa hujjatidagi jadvalga
    qarab qo'shing:

        sarlavha      -> CharField(max_length=200)
        muallif       -> CharField(max_length=100)
        matn          -> TextField()
        korishlar     -> PositiveIntegerField(default=0)
        chop_etilgan  -> BooleanField(default=False)
        sana          -> DateTimeField(auto_now_add=True)

    Pastdagi "Kitob" misoliga qarang — usul bir xil, faqat
    maydon nomlari va modeli boshqa. O'zingiz moslashtiring.
    """

    # --- shu yerga maydonlarni yozing ---
    sarlavha = models.CharField(max_length=200)
    muallif = models.CharField(max_length=100)
    matn = models.TextField()
    korishlar = models.PositiveIntegerField(default=0)
    chop_etilgan = models.BooleanField(default=False)
    sana = models.DateField(auto_now_add=True)

    def __str__(self):
        # TODO: sarlavhani qaytaring, masalan: return self.sarlavha
        return self.sarlavha


# ======================================================================
# MISOL — faqat tushunish uchun (vazifaning bir qismi emas, ko'chirmang)
#
# Bu "Kitob" modeli — hujjatdagi "Tadbir" namunasidan ham, sizning
# "Maqola" vazifangizdan ham boshqa, uchinchi bir misol. Maqsad — model
# qanday yozilishini yana bir bor ko'rsatish, xolos.
# ======================================================================
#
# class Kitob(models.Model):
#     nomi = models.CharField(max_length=150)
#     muqova_rangi = models.CharField(max_length=50)
#     sahifalar_soni = models.PositiveIntegerField(default=0)
#     nashr_qilingan = models.BooleanField(default=False)
#     qoshilgan_sana = models.DateTimeField(auto_now_add=True)
#
#     def __str__(self):
#         return self.nomi
