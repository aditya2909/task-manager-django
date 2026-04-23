from datetime import date
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['POST'])
def check_overdue(request):

    due_date = request.data.get("due_date")
    status = request.data.get("status")
    new_status = request.data.get("new_status")
    role = request.data.get("role")

    today = str(date.today())

    # Rule 1: auto overdue
    if due_date < today and status != "DONE":
        return Response({
            "status": "OVERDUE",
            "message": "Task marked overdue"
        })

    # Rule 2: overdue cannot go back
    if status == "OVERDUE" and new_status == "IN_PROGRESS":
        return Response({
            "error": "Cannot move overdue task back to IN_PROGRESS"
        }, status=400)

    # Rule 3: only admin can close overdue
    if status == "OVERDUE" and new_status == "DONE":
        if role != "admin":
            return Response({
                "error": "Only admin can close overdue tasks"
            }, status=403)

    return Response({
        "status": new_status
    })