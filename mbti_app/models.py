from django.db import models

class TestResult(models.Model):
    """Model to store MBTI test results"""
    mbti_type = models.CharField(max_length=4)
    name = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Store individual dimension scores
    e_i_score = models.IntegerField(default=0)  # Extrovert vs Introvert
    s_n_score = models.IntegerField(default=0)  # Sensing vs Intuition
    t_f_score = models.IntegerField(default=0)  # Thinking vs Feeling
    j_p_score = models.IntegerField(default=0)  # Judging vs Perceiving
    
    def __str__(self):
        return f"{self.name or 'Anonymous'} - {self.mbti_type}"
    
    class Meta:
        ordering = ['-created_at']
