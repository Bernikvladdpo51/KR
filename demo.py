import requests
url = 'http://127.0.0.1:8080/'
s = requests.Session()
s.get(url,timeout=8).raise_for_status()
for room,team,expected in [('201','ДПО51',201),
                           ('201','ДПО52',409),
                           ('305','ДПО52',201),
                           ('999','ДПО51',400)]:
    data = dict(room=room,team=team,day='2027-02-15',slot='09:00',
                csrfmiddlewaretoken=s.cookies['csrftoken'])
    r = s.post(url,data=data,timeout=10)
    print(room,team,'15.02.2027 09:00','expected',expected,'HTTP',r.status_code)
    assert r.status_code == expected
assert s.get(url,timeout=8).text.count('<td>2027-02-15</td>') == 2
print('PASS: two bookings')
