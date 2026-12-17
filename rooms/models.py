from django.db import models

class Room(models.Model):
    number = models.CharField(max_length=8, primary_key=True)

class Booking(models.Model):
    room = models.ForeignKey(Room, on_delete=models.PROTECT)
    day = models.DateField()
    slot = models.TimeField()
    team = models.CharField(max_length=24)

    class Meta:
        ordering = ['day','slot','room_id']
        constraints = [models.UniqueConstraint(
            fields=['room','day','slot'], name='one_room_per_slot')]
