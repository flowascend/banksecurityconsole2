import os
from django.core.management import execute_from_command_line
import django
from django.utils.timezone import localtime
from datetime import timedelta
import utils

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'project.settings')
django.setup()

from datacenter.models import Passcard
from datacenter.models import Visit

def get_non_closed_visits() -> list[Visit]:
    non_closed_visits = []
    for visit in Visit.objects.all():
        if visit.leaved_at:
            continue
        non_closed_visits.append(visit)
    return non_closed_visits


def get_passcard_visits(passcard: Passcard) -> list[Visit]:
    return list(Visit.objects.filter(passcard=passcard))


def get_time_in_vault(visit: Visit) -> timedelta:
    if not visit.leaved_at:
        seconds = (localtime() - visit.entered_at).total_seconds()
    else:
        seconds = (visit.leaved_at - visit.entered_at).total_seconds()
    return timedelta(seconds=seconds)


def is_suspicious(visit: Visit):
    if get_time_in_vault(visit=visit).total_seconds() < 3600:
        return False
    return True


def get_visits_info(visits: list[Visit]) -> list[dict]:
    visits_info = []
    for visit in visits:
        visits_info.append({
            "who_entered": visit.passcard.owner_name,
            "entered_at": visit.entered_at,
            "duration": utils.ftime(get_time_in_vault(visit))
        })
    return visits_info


def get_passcard_visits_info(visits: list[Visit]) -> list[dict]:
    visits_info = []
    for visit in visits:
        visits_info.append({
            "entered_at": visit.entered_at,
            "duration": utils.ftime(get_time_in_vault(visit)),
            "is_strange": is_suspicious(visit=visit)
        })
    return visits_info
