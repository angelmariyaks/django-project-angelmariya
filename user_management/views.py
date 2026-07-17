from django.contrib import messages
from urllib import request
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .models import Register,Skill, Course,Enrollment,Message,Review,Payment
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404

def skill_detail(request, id):
    skill = get_object_or_404(Skill, id=id)
    return render(request, 'skill_detail.html', {'skill': skill})
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')
def home(request):
    return render(request, 'home.html')
@login_required
def add_skill(request):
    if request.method == 'POST':
        skill_name = request.POST['skill_name']
        category = request.POST['category']
        description = request.POST['description']
        experience = request.POST['experience']

        skill = Skill.objects.create(
            user=request.user,
            skill_name=skill_name,
            category=category,
            description=description,
            experience=experience
        )

        messages.success(request, "Skill added successfully.")
        return redirect("dashboard")

    return render(request, 'add_skill.html')

from django.contrib.auth import get_user_model
from django.contrib import messages

User = get_user_model()

def signup(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        age = request.POST["age"]
        address = request.POST["address"]
        password = request.POST["password"]

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect("signup")

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            phone=phone,
            age=age,
            address=address,
        )

        messages.success(request, "Account created successfully.")
        return redirect("signin")

    return render(request, "signup.html")

def signin(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Welcome!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'signin.html')
@login_required
def logout_user(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("home")
def search_skill(request):
    query = request.GET.get('q')

    if query:
        skills = Skill.objects.filter(skill_name__icontains=query)
    else:
        skills = Skill.objects.all()

    return render(request, 'search.html', {'skills': skills})
from django.shortcuts import render, redirect, get_object_or_404

def edit_skill(request, skill_id):
    skill = get_object_or_404(Skill, id=skill_id)

    # Only the owner can edit
    if skill.user != request.user:
        return redirect("dashboard")

    if request.method == "POST":
        skill.skill_name = request.POST["skill_name"]
        skill.description = request.POST["description"]
        skill.save()
        messages.success(request, "Skill updated successfully.")
        return redirect("skill_detail", id=skill.id)

    return render(request, "edit_skill.html", {"skill": skill})
def delete_skill(request, skill_id):
    skill = Skill.objects.get(id=skill_id)

    if skill.user != request.user:
        return redirect("dashboard")

    if request.method == "POST":
        skill.delete()
        messages.success(request, "Skill deleted successfully.")
        return redirect("dashboard")

    return render(request, "delete_skill.html", {"skill": skill})
@login_required
def profile(request):
    user = request.user
    skills = Skill.objects.filter(user=user)

    return render(request, "profile.html", {
        "user": user,
        "skills": skills
    })
@login_required
def edit_profile(request):

    if request.method == "POST":
        request.user.username = request.POST["username"]
        request.user.email = request.POST["email"]

        request.user.save()

        return redirect("profile")

    return render(request, "edit_profile.html")
@login_required
def add_course(request):

    if request.method == "POST":
        title = request.POST["title"]
        category = request.POST["category"]
        description = request.POST["description"]
        duration = request.POST["duration"]
        fee = request.POST["fee"]

        Course.objects.create(
            user=request.user,
            title=title,
            category=category,
            description=description,
            duration=duration,
            fee=fee,
        )

        messages.success(request, "Course created successfully.")
        return redirect("dashboard")

    return render(request, "add_course.html")
@login_required
def view_courses(request):
    courses = Course.objects.all()

    return render(request, "view_courses.html", {
        "courses": courses
    })
@login_required
def course_detail(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    return render(request, "course_detail.html", {
        "course": course
    })
@login_required
def enroll_course(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    already_enrolled = Enrollment.objects.filter(
        user=request.user,
        course=course
    ).exists()

    if already_enrolled:
        messages.warning(request, "You are already enrolled in this course.")
    else:
        Enrollment.objects.create(
            user=request.user,
            course=course
        )
        messages.success(request, "Course enrolled successfully.")

    return redirect("course_detail", course_id=course.id)
@login_required
def payment(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == "POST":

        Payment.objects.create(
            user=request.user,
            course=course,
            amount=course.fee,
            payment_status="Paid"
        )

        Enrollment.objects.get_or_create(
            user=request.user,
            course=course
        )

        messages.success(request, "Payment Successful!")

        return redirect("payment_success")

    return render(request, "payment.html", {
        "course": course
    })
@login_required
def payment_success(request):
    return render(request, "payment_success.html")
@login_required
def recommendations(request):

    user_skills = Skill.objects.filter(user=request.user)

    categories = []

    for skill in user_skills:
        categories.append(skill.category)

    recommended_courses = Course.objects.filter(
        category__in=categories
    )

    return render(request, "recommendations.html", {
        "courses": recommended_courses
    })
@login_required
def certificate(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    enrollment = Enrollment.objects.filter(
        user=request.user,
        course=course
    ).exists()

    if not enrollment:
        messages.error(request, "You must enroll in this course first.")
        return redirect("course_detail", course_id=course.id)

    return render(request, "certificate.html", {
        "course": course
    })
@login_required
def inbox(request):
    messages = Message.objects.filter(receiver=request.user).order_by("-sent_at")

    return render(request, "inbox.html", {
        "messages": messages
    })
from django.contrib.auth import get_user_model
User = get_user_model()

@login_required
def chat(request, user_id):

    other_user = get_object_or_404(User, id=user_id)

    chats = Message.objects.filter(
        sender__in=[request.user, other_user],
        receiver__in=[request.user, other_user]
    ).order_by("sent_at")

    if request.method == "POST":
        content = request.POST["content"]

        Message.objects.create(
            sender=request.user,
            receiver=other_user,
            content=content
        )

        messages.success(request, "Message sent successfully.")
        return redirect("chat", user_id=other_user.id)

    return render(request, "chat.html", {
        "other_user": other_user,
        "chats": chats
    })
@login_required
def add_review(request, course_id):
    course = get_object_or_404(Course, id=course_id)

    if request.method == "POST":
        rating = request.POST["rating"]
        comment = request.POST["comment"]

        Review.objects.create(
            user=request.user,
            course=course,
            rating=rating,
            comment=comment
        )

        messages.success(request, "Review submitted successfully.")
        return redirect("course_detail", course_id=course.id)

    return render(request, "add_review.html", {
        "course": course
    })
@login_required
def admin_dashboard(request):

    if not request.user.is_superuser:
        messages.error(request, "Only Admin can access this page.")
        return redirect("dashboard")

    context = {
        "total_users": Register.objects.count(),
        "total_skills": Skill.objects.count(),
        "total_courses": Course.objects.count(),
        "total_enrollments": Enrollment.objects.count(),
        "total_payments": Payment.objects.count(),
        "total_messages": Message.objects.count(),
    }

    return render(request, "admin_dashboard.html", context)