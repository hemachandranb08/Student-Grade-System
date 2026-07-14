from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    mark1 = models.IntegerField()
    mark2 = models.IntegerField()
    mark3 = models.IntegerField()
    average = models.FloatField(blank=True, null=True)
    grade = models.CharField(max_length=2, blank=True)

    def save(self, *args, **kwargs):
        # Calculate average
        self.average = (self.mark1 + self.mark2 + self.mark3) / 3

        # Calculate grade
        if self.average >= 90:
            self.grade = "A+"
        elif self.average >= 80:
            self.grade = "A"
        elif self.average >= 70:
            self.grade = "B"
        elif self.average >= 60:
            self.grade = "C"
        elif self.average >= 50:
            self.grade = "D"
        else:
            self.grade = "F"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name