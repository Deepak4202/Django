from django.db import models

from django import forms

class Director(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Movieslist(models.Model):
    moviename = models.CharField(max_length=100)
    releasedate = models.DateField()
    heroname = models.CharField(max_length=100)
    collection = models.DecimalField(max_digits=15, decimal_places=2)
    directorname = models.ForeignKey(Director, on_delete=models.CASCADE)

    def __str__(self):
        return self.moviename


class MoveForm(forms.ModelForm):
    class Meta:
        model = Movieslist
        fields = "__all__"