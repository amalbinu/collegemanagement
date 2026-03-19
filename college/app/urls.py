from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [

path('',views.login_user,name='login'),

path('signup/',views.signup,name='signup'),

path('admin_home/',views.admin_home,name='admin_home'),
path('teacher_home/',views.teacher_home,name='teacher_home'),
path('profile/', views.profile, name='profile'),
path('edit_profile/', views.edit_profile, name='edit_profile'),

path('add_course/',views.add_course,name='add_course'),
path('add_student/',views.add_student,name='add_student'),

path('show_teachers/',views.show_teachers,name='show_teachers'),
path('delete_teacher/<int:id>/',views.delete_teacher,name='delete_teacher'),

path('show_students/',views.show_students,name='show_students'),
path('edit_student/<int:id>/',views.edit_student,name='edit_student'),
path('delete_student/<int:id>/',views.delete_student,name='delete_student'),

path('logout/',views.logout_user,name='logout'),

]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)