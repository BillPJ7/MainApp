from django.db import models
########## Multiply ###########
class Player(models.Model):
    name = models.CharField(max_length=20)
    wrong = models.IntegerField(default=0)
    seconds = models.DecimalField(max_digits = 7,decimal_places=3, default=0)
    launcher = models.BooleanField(default=False)
    winner = models.BooleanField(default=False)
    
class Status(models.Model):
    status = models.CharField(max_length=5)
########## Song queue ###########    
class Artist(models.Model):
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=20)
    
class Song(models.Model):
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    played = models.IntegerField(default=0)
########## Juggling act ###########    
class Act(models.Model):
    name = models.CharField(max_length=50)
    status = models.CharField(max_length=7)

class Routine(models.Model):
    act = models.ForeignKey(Act, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    number = models.IntegerField()
    
class PlayerJugAct(models.Model):
    name = models.CharField(max_length=20)
    performer = models.BooleanField(default=False)
    winner = models.BooleanField(default=False)
    off = models.IntegerField(default=0)
    
class Entry(models.Model):
    player = models.ForeignKey(PlayerJugAct, on_delete=models.CASCADE)
    routine = models.ForeignKey(Routine, on_delete=models.CASCADE)
    drops = models.IntegerField()
    
class Image(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='images')
    def __str__(self):
        return self.title