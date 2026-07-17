from django.db import models
from django.contrib.auth.models import AbstractUser

class Register(AbstractUser):
    phone = models.CharField(max_length=15)
    age = models.IntegerField(default=18)
    address = models.TextField()
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return self.username


class Skill(models.Model):
    user = models.ForeignKey(Register, on_delete=models.CASCADE)

    skill_name = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    description = models.TextField()
    experience = models.CharField(max_length=100)

    def __str__(self):
        return self.skill_name
class Course(models.Model):
    user = models.ForeignKey(Register, on_delete=models.CASCADE)

    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    description = models.TextField()
    duration = models.CharField(max_length=100)
    fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)

    def __str__(self):
        return self.title
class Enrollment(models.Model):
    user = models.ForeignKey(Register, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.course.title}"
class Payment(models.Model):
    user = models.ForeignKey(Register, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    amount = models.DecimalField(max_digits=8, decimal_places=2)

    payment_status = models.CharField(
        max_length=20,
        default="Pending"
    )

    paid_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.course.title}"
class Review(models.Model):
    user = models.ForeignKey(Register, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)

    rating = models.IntegerField()
    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.course.title}"
class Message(models.Model):
    sender = models.ForeignKey(
        Register,
        on_delete=models.CASCADE,
        related_name="sent_messages"
    )
    receiver = models.ForeignKey(
        Register,
        on_delete=models.CASCADE,
        related_name="received_messages"
    )
    content = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} -> {self.receiver}"