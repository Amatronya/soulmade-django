from django.db import models
from django.contrib.auth.models import User

class Artist(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='artist_profile', verbose_name="Пользователь")
    name = models.CharField(max_length=100, verbose_name="Имя автора / Псевдоним")
    bio = models.TextField(blank=True, verbose_name="О себе / Творческое кредо")
    avatar = models.ImageField(upload_to='artists/', blank=True, null=True, verbose_name="Аватарка автора")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"


class Product(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='products', verbose_name="Автор работы")
    title = models.CharField(max_length=200, verbose_name="Название изделия")
    description = models.TextField(verbose_name="Описание / Материалы")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена (руб.)")
    image = models.ImageField(upload_to='products/', verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    def __str__(self):
        return f"{self.title} (от {self.artist.name})"

    class Meta:
        verbose_name = "Изделие"
        verbose_name_plural = "Изделия"


# НОВЫЙ ДВИЖОК: Публикации этапов работы / Блог процесса
class ProcessPost(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='posts', verbose_name="Автор публикации")
    title = models.CharField(max_length=200, verbose_name="Тема этапа (Например: Эскиз куртки)")
    content = models.TextField(verbose_name="Описание процесса / Мысли художника")
    image = models.ImageField(upload_to='posts/', blank=True, null=True, verbose_name="Фото процесса (WIP)")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")

    def __str__(self):
        return f"Пост: {self.title} (от {self.artist.name})"

    class Meta:
        verbose_name = "Пост процесса (WIP)"
        verbose_name_plural = "Посты процесса (WIP)"


class Order(models.Model):
    STATUS_CHOICES = [
        ('sketch', 'Эскиз (Согласование концепта)'),
        ('process', 'Детализация (Отрисовка)'),
        ('final', 'Финал (Готово к отправке)'),
        ('delivered', 'Доставлено клиенту'),
    ]
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name="Заказанный товар")
    client_name = models.CharField(max_length=100, verbose_name="Имя клиента")
    client_phone = models.CharField(max_length=20, verbose_name="Телефон / Telegram")
    comment = models.TextField(blank=True, verbose_name="Комментарий к заказу")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='sketch', verbose_name="Статус изготовления")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заказа")

    def __str__(self):
        return f"Заказ №{self.id} на {self.product.title}"

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"