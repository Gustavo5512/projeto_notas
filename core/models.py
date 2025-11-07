from django.db import models
from django.contrib.auth.models import User

class Categoria(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome

class Nota(models.Model):
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='notas')
    imagem = models.ImageField(upload_to='notas_imagens/')
    descricao = models.CharField(max_length=200, blank=True, null=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f'Nota de {self.categoria.nome} em {self.data_criacao.strftime("%d/%m/%Y")}'