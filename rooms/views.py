import json, datetime, requests
from django.db import IntegrityError, transaction
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Room, Booking

API = 'http://registry:8000/bookings'
SLOTS = ['09:00','10:45','12:30','14:15']

def valid(day, slot, team):
    try:
        date = datetime.date.fromisoformat(day)
    except ValueError:
        return False
    return (date.isoformat() == day and slot in SLOTS
            and 1 <= len(team) <= 24
            and all(c.isalnum() or c == '-' for c in team))

@csrf_exempt
@require_http_methods(['GET','POST'])
def bookings(request):
    if request.method == 'GET':
        rows = [[b.room_id, b.day.isoformat(),
                 b.slot.strftime('%H:%M'), b.team]
                for b in Booking.objects.all()]
        nums = list(Room.objects.order_by('number')
                    .values_list('number',flat=True))
        return JsonResponse(dict(rows=rows,rooms=nums))
    try:
        data = json.loads(request.body)
        room, day, slot, team = [data[k] for k in
                                 ('room','day','slot','team')]
        if not all(isinstance(x,str) for x in (room,day,slot,team)):
            raise ValueError
        if not valid(day,slot,team) or not Room.objects.filter(pk=room).exists():
            raise ValueError
    except (ValueError, KeyError, TypeError):
        return JsonResponse({'error':'invalid'},status=400)
    try:
        with transaction.atomic():
            Booking.objects.create(room_id=room,day=day,slot=slot,team=team)
    except IntegrityError as e:
        if e.__cause__.diag.constraint_name != 'one_room_per_slot':
            raise
        return JsonResponse({'error':'busy'},status=409)
    return JsonResponse({'saved':True},status=201)

@require_http_methods(['GET','POST'])
def index(request):
    status, message = 200, ''
    data = dict(rows=[],rooms=[])
    try:
        if request.method == 'POST':
            fields = {k:request.POST.get(k) for k in
                      ('room','day','slot','team')}
            status = requests.post(API,json=fields,timeout=4).status_code
            message = {201:'Бронь подтверждена',409:'Аудитория занята',
                       400:'Проверьте данные'}.get(status,'Ошибка записи')
        result = requests.get(API,timeout=4)
        result.raise_for_status()
        data = result.json()
    except requests.RequestException:
        status, message = 503, 'Реестр недоступен. Проверьте расписание позже'
    return render(request,'index.html',
                  dict(**data,slots=SLOTS,message=message),status=status)
