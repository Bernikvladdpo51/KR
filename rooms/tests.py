from django.test import TestCase
from .models import Room, Booking
from .views import valid

class Rules(TestCase):
    def test_calendar(self):
        self.assertFalse(valid('2027-02-29','09:00','ДПО51'))
    def test_leap_year(self):
        self.assertTrue(valid('2028-02-29','09:00','ДПО51'))
    def test_slot(self):
        self.assertFalse(valid('2027-02-15','09:01','ДПО51'))
    def test_team(self):
        self.assertFalse(valid('2027-02-15','09:00',''))
    def test_length(self):
        self.assertFalse(valid('2027-02-15','09:00','A'*25))

class Registry(TestCase):
    def setUp(self):
        for number in ['201','305']:
            Room.objects.create(number=number)

    def send(self,**changes):
        data = dict(room='201',day='2027-02-15',slot='09:00',team='ДПО51')
        data.update(changes)
        return self.client.post('/bookings',data,
            content_type='application/json').status_code

    def test_conflict(self):
        self.assertEqual(self.send(),201)
        self.assertEqual(self.send(team='ДПО52'),409)
        self.assertEqual(Booking.objects.get().team,'ДПО51')

    def test_unknown(self):
        self.assertEqual(self.send(room='999'),400)

    def test_order(self):
        self.assertEqual(self.send(room='305'),201)
        self.assertEqual(self.send(),201)
        self.assertEqual(self.send(slot='10:45'),201)
        self.assertEqual(self.send(day='2027-02-14'),201)
        rows = self.client.get('/bookings').json()['rows']
        self.assertEqual([r[:3] for r in rows],[
            ['201','2027-02-14','09:00'],['201','2027-02-15','09:00'],
            ['305','2027-02-15','09:00'],['201','2027-02-15','10:45']])

    def test_bad_json(self):
        self.assertEqual(self.client.post('/bookings','{',
            content_type='application/json').status_code,400)
