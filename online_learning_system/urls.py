from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_redirect_view, name='home'),
    
    # Standard Login/Logout Router Engine links
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Specific Dashboard Layout Addresses
    path('dashboard/student/', views.student_dashboard, name='student_dashboard'),
    path('classroom/<int:enrollment_id>/', views.classroom_view, name='classroom'),
    path('dashboard/instructor/', views.instructor_dashboard, name='instructor_dashboard'),
    path('dashboard/employee/', views.employee_dashboard, name='employee_dashboard'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)