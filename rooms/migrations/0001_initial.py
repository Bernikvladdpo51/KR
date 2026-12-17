from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Room',fields=[
            ('number',models.CharField(primary_key=True,
                                       max_length=8,serialize=False))]),
        migrations.CreateModel(name='Booking',fields=[
            ('id',models.BigAutoField(primary_key=True,auto_created=True,
                                      serialize=False,verbose_name='ID')),
            ('day',models.DateField()),
            ('slot',models.TimeField()),
            ('team',models.CharField(max_length=24)),
            ('room',models.ForeignKey(to='rooms.room',
                                     on_delete=models.PROTECT))],
            options={'ordering':['day','slot','room_id'],
                'constraints':[models.UniqueConstraint(
                    fields=['room','day','slot'],name='one_room_per_slot')]})]
