from django.db import models

class Todo(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField(null=True, blank=True)  # add due date
    resolved = models.BooleanField(default=False)           # add resolved flag

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['due_date']