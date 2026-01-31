from django.db import models

class Decision(models.Model):

    MOOD_CHOICES = [
        ('happy', '😊Xursand'),
        ('neutral', '😐Oddiy'),
        ('sad', '😔Xafa'),
        ('angry', '😡Jahli chiqqan'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(null=True, blank=True)
    mood = models.CharField(
        max_length=20,
        choices=MOOD_CHOICES
    )
    importance = models.IntegerField()
    decision_date = models.DateField()
    result = models.TextField(null=True, blank=True)
    is_successful = models.BooleanField(default=False)
    created_at = models.DateField(auto_now_add=True)

    
    class Meta:
        db_table = "decisions"
        
    def __str__(self):  
        return self.title