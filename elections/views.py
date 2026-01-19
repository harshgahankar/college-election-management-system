from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Voter, Candidate

@api_view(['GET'])
def candidates(request):
    data = list(Candidate.objects.values())
    return Response(data)

@api_view(['POST'])
def vote(request):
    student_id = request.data.get('student_id')
    candidate_id = request.data.get('candidate_id')
    
    if not student_id:
        return Response({"error": "Student ID required"}, status=400)

    student_id = student_id.strip()

    try:
        voter = Voter.objects.get(student_id__iexact=student_id)
    except Voter.DoesNotExist:
        return Response({"error": "Voter not found"}, status=404)

    if voter.has_voted:
        return Response({"error": "Already voted"}, status=400)

    try:
        candidate = Candidate.objects.get(id=candidate_id)
    except Candidate.DoesNotExist:
        return Response({"error": "Candidate not found"}, status=404)
        
    candidate.votes += 1
    candidate.save()

    voter.has_voted = True
    voter.save()

    return Response({"success": "Vote counted"})

@api_view(['POST'])
def authenticate_voter(request):
    student_id = request.data.get("student_id")
    password = request.data.get("password")

    if not student_id or not password:
        return Response({"valid": False, "error": "Missing credentials"})
    
    student_id = student_id.strip()
    
    try:
        voter = Voter.objects.get(student_id__iexact=student_id)
        if voter.password == password:
            return Response({"valid": True, "has_voted": voter.has_voted})
        else:
            return Response({"valid": False, "error": "Incorrect password"})
    except Voter.DoesNotExist:
        return Response({"valid": False, "error": "Student ID not found"})
    except Exception:
        return Response({"valid": False, "error": "Server error"})
    
@api_view(['GET'])
def results(request):
    candidates = list(Candidate.objects.values('name', 'department', 'votes'))
    total_votes = sum(c['votes'] for c in candidates)
    return Response({
        "candidates": candidates,
        "total_votes": total_votes
    })
