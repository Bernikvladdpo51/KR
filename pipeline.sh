#!/bin/sh
set -eu
dc() { sudo docker-compose "$@"; }
git log -1 --oneline
if [ ! -f .env ]; then
  (umask 077
   echo "PG_KEY=$(openssl rand -hex 24)" > .env
   echo "APP_KEY=$(openssl rand -hex 40)" >> .env)
fi
sudo docker build -t kr03:candidate .
dc up -d db
for i in $(seq 1 30); do
  dc exec -T db pg_isready -U rooms && break
  sleep 1
done
sudo docker run --rm --network kr03_default --env-file .env \
  -e ROLE=registry kr03:candidate python manage.py test rooms -v 2
sudo docker tag kr03:candidate kr03:local
dc run --rm -T registry python manage.py migrate --noinput
dc run --rm -T registry python manage.py shell -c \
  "from rooms.models import Room; [Room.objects.get_or_create(number=n) for n in ('201','305','412')]"
dc up -d
for i in $(seq 1 20); do
  if wget -qO- http://127.0.0.1:8080/ | grep -q 'Расписание'; then
    echo 'GET / 200 OK - schedule available'
    exit 0
  fi
  sleep 1
done
exit 1
