from django.db import models

class Prediction(models.Model):


    area = models.FloatField()
    bedrooms = models.IntegerField()

    latitude = models.FloatField()
    longitude = models.FloatField()

    predicted_price = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.predicted_price

