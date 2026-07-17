from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('signin/', views.signin, name='signin'),
    path('logout/', views.logout_user, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('add_skill/', views.add_skill, name='add_skill'),
    path('search/', views.search_skill, name='search_skill'),
    path('skill/<int:id>/', views.skill_detail, name='skill_detail'),
    path("skill/<int:skill_id>/edit/", views.edit_skill, name="edit_skill"),
    path("skill/<int:skill_id>/delete/", views.delete_skill, name="delete_skill"),
    path("profile/", views.profile, name="profile"),
    path("profile/edit/", views.edit_profile, name="edit_profile"),
    path("add_course/", views.add_course, name="add_course"),
    path("courses/", views.view_courses, name="view_courses"),
    path("course/<int:course_id>/", views.course_detail, name="course_detail"),
    path("course/<int:course_id>/enroll/",views.enroll_course,name="enroll_course"),
    path("inbox/", views.inbox, name="inbox"),
    path("chat/<int:user_id>/", views.chat, name="chat"),
    path("course/<int:course_id>/review/",views.add_review,name="add_review"),
    path("course/<int:course_id>/payment/", views.payment, name="payment"),
    path("payment_success/", views.payment_success, name="payment_success"),
    path("recommendations/", views.recommendations, name="recommendations"),
    path("certificate/<int:course_id>/", views.certificate, name="certificate"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),
]