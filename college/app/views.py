from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Course, Teacher, Student, AdminProfile
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


# ================= SIGNUP =================
def signup(request):
    courses = Course.objects.all()

    if request.method == "POST":

        first_name = request.POST.get('fname')
        last_name = request.POST.get('lname')
        username = request.POST.get('uname')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')
        email = request.POST.get('email')

        address = request.POST.get('address')
        age = request.POST.get('age')
        contact = request.POST.get('contact')
        course_id = request.POST.get('course')
        image = request.FILES.get('image')

        print("FORM SUBMITTED")   # ✅ debug

        if password == cpassword:

            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists")
                return redirect('signup')

            # ✅ Save user
            user = User.objects.create_user(
                first_name=first_name,
                last_name=last_name,
                username=username,
                password=password,
                email=email
            )

            # ✅ Save teacher
            course = Course.objects.get(id=course_id)

            Teacher.objects.create(
                user=user,
                course=course,
                address=address,
                age=age,
                contact=contact,
                image=image
            )

            messages.success(request, "Registration successful")
            return redirect('login')

        else:
            messages.error(request, "Password not matching")

    return render(request, 'signup.html', {'courses': courses})


# ================= LOGIN =================
def login_user(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)

        if user is not None:

            login(request, user)

            if user.is_staff:
                return redirect('admin_home')
            else:
                return redirect('teacher_home')

        else:
            messages.error(request, "Invalid credentials")
            return redirect('login')   # ✅ IMPORTANT

    return render(request, 'login.html')


# ================= ADMIN =================
@login_required(login_url='login')
def admin_home(request):

    if not request.user.is_staff:
        return redirect('teacher_home')

    return render(request, 'admin_home.html')

@login_required(login_url='login')
def profile(request):

    if not request.user.is_staff:
        return redirect('teacher_home')

    profile, created = AdminProfile.objects.get_or_create(user=request.user)

    return render(request, 'admin_profile.html', {
        'profile': profile
    })


@login_required(login_url='login')
def edit_profile(request):

    if not request.user.is_staff:
        return redirect('teacher_home')

    if request.method == "POST":
        request.user.first_name = request.POST.get('first_name')
        request.user.last_name = request.POST.get('last_name')
        request.user.email = request.POST.get('email')
        request.user.save()

        messages.success(request, "Profile updated")
        return redirect('profile')

    return render(request, 'admin_edit_profile.html')


@login_required(login_url='login')
def edit_profile(request):
    profile, created = AdminProfile.objects.get_or_create(user=request.user)

    if request.method == "POST":
        print("files:",request.FILES)
        user = request.user

        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.email = request.POST.get('email')
        user.save()

        profile.address = request.POST.get('address')
        profile.age = request.POST.get('age')
        profile.contact = request.POST.get('contact')

        if request.FILES.get('image'):
            profile.image = request.FILES.get('image')

        profile.save()

        return redirect('profile')

    return render(request, 'admin_edit_profile.html', {'profile': profile})
# ================= TEACHER =================
@login_required(login_url='login')
def teacher_home(request):

    if request.user.is_staff:
        return redirect('admin_home')

    return render(request, 'teacher_home.html')


# ================= COURSE =================
@login_required(login_url='login')
def add_course(request):

    if request.method == "POST":
        cname = request.POST['cname']
        fee = request.POST['fee']

        Course.objects.create(course_name=cname, course_fee=fee)

        messages.success(request, "Course added")
        return redirect('add_course')

    return render(request, 'add_course.html')


# ================= STUDENT =================
@login_required(login_url='login')
def add_student(request):

    courses = Course.objects.all()

    if request.method == "POST":

        name = request.POST['name']
        address = request.POST['address']
        age = request.POST['age']
        date = request.POST['date']
        course_id = request.POST['course']

        course = Course.objects.get(id=course_id)

        Student.objects.create(
            fullname=name,
            address=address,
            age=age,
            joining_date=date,
            course=course
        )

        messages.success(request, "Student added")
        return redirect('add_student')

    return render(request, 'add_student.html', {'courses': courses})


@login_required(login_url='login')
def show_students(request):
    students = Student.objects.all()
    return render(request, 'show_students.html', {'students': students})


@login_required(login_url='login')
def edit_student(request, id):

    student = Student.objects.get(id=id)
    courses = Course.objects.all()

    if request.method == "POST":

        student.fullname = request.POST['name']
        student.address = request.POST['address']
        student.age = request.POST['age']
        student.joining_date = request.POST['date']

        course = Course.objects.get(id=request.POST['course'])
        student.course = course

        student.save()

        messages.success(request, "Student updated")
        return redirect('show_students')

    return render(request, 'edit_student.html', {
        'student': student,
        'courses': courses
    })


@login_required(login_url='login')
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('show_students')


# ================= TEACHER TABLE =================
@login_required(login_url='login')
def show_teachers(request):
    teachers = Teacher.objects.all()
    return render(request, 'show_teachers.html', {'teachers': teachers})


@login_required(login_url='login')
def delete_teacher(request, id):
    teacher = Teacher.objects.get(id=id)
    user = teacher.user
    user.delete()
    teacher.delete()
    return redirect('show_teachers')


# ================= LOGOUT =================
def logout_user(request):
    logout(request)
    return redirect('login')