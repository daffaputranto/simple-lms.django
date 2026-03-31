from django.db import connection
from .models import Course


def without_optimization():
    connection.queries_log.clear()

    courses = Course.objects.all()
    for c in courses:
        print(c.instructor.username)

    print("Query count (tanpa optimasi):", len(connection.queries))


def with_optimization():
    connection.queries_log.clear()

    courses = Course.objects.select_related('instructor')
    for c in courses:
        print(c.instructor.username)

    print("Query count (optimized):", len(connection.queries))
    