from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Course, Enrollment

def home_redirect_view(request):
    """Checks user role upon login and routes them to the correct dashboard"""
    if not request.user.is_authenticated:
        return redirect('login')
    
    if request.user.role == 'student':
        return redirect('student_dashboard')
    elif request.user.role == 'instructor':
        return redirect('instructor_dashboard')
    elif request.user.role == 'employee':
        return redirect('employee_dashboard')
    return redirect('login')

@login_required
def student_dashboard(request):
    enrollments = Enrollment.objects.filter(student__user=request.user)
    return render(request, 'core/student_dashboard.html', {'enrollments': enrollments})

@login_required
def instructor_dashboard(request):
    courses = Course.objects.filter(instructor__user=request.user)
    return render(request, 'core/instructor_dashboard.html', {'courses': courses})

@login_required
def employee_dashboard(request):
    context = {
        'total_courses': Course.objects.count(),
        'total_enrollments': Enrollment.objects.count(),
    }
    return render(request, 'core/employee_dashboard.html', context)
@login_required
def classroom_view(request, enrollment_id):
    # This will load a classroom space for a specific course enrollment
    return render(request, 'core/classroom.html', {'id': enrollment_id})