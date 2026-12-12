from django.db import models


# Create your models here.
class Genre(models.Model):
    name = models.CharField(max_length=64, unique=True)

    def __str__(self):
        return self.name


class Platform(models.Model):
    name = models.CharField(max_length=64, unique=True)
    
    def __str__(self):
        return self.name


class Developer(models.Model):
    name = models.CharField(max_length=64, unique=True)
    
    def __str__(self):
        return self.name


class Game(models.Model):
    title = models.CharField(max_length=128, unique=True, null=False)
    description = models.TextField(null=True)
    release_date = models.DateField()
    cover = models.URLField()
    story_time = models.IntegerField()
    complete_the_game = models.IntegerField()

    #روابط مربوط به معرفی بازی ها
    developer = models.ManyToManyField(Developer, related_name="games",
                                         blank=True)
    genre = models.ManyToManyField(Genre, related_name="games", blank=True)
    platform = models.ManyToManyField(Platform, related_name="games",
                                        blank=True)
    
    def __str__(self):
        return self.title


"""
هر بازی تصاویر و ویدیو های مربوط به خودش را دارا است 
"""
class GameImage(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE,
                             related_name="images")

    img = models.URLField()
    name = models.CharField(max_length=64, null=True, blank=True)

    def __str__(self):
        return f"{self.game.title} ---> {self.name}"


class GameVideo(models.Model):
    game = models.ForeignKey(Game, on_delete=models.CASCADE,
                             related_name="videos")

    vid = models.URLField()
    name = models.CharField(max_length=64, null=True, blank=True)

    def __Str__(self):
        return f"{self.game.title} ---> {self.name}"