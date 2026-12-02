from django.http import JsonResponse

STUDENTS = [
    {"id": 1, "name": "Ana Popescu", "year": 3},
    {"id": 2, "name": "Radu Ionescu", "year": 3},
]


# TODO 1 (E2.c): importați și aplicați decoratorul require_GET pentru student_list.
def student_list(request):
    return JsonResponse({"items": STUDENTS})


def student_detail(request, student_id):
    # TODO 2 (E2.a): căutați student_id în STUDENTS; returnați JSON (200)
    # sau generați un răspuns 404 dacă studentul nu există.
    return JsonResponse({"detail": "De implementat: student_detail"}, status=501)


def health(request):
    # TODO 3 (E2.b): returnați codul 200 și obiectul JSON cerut în enunț.
    return JsonResponse({"detail": "De implementat: health"}, status=501)
