from django.shortcuts import render
import joblib
import pandas as pd
from .models import Prediction

# Load ML model
model = joblib.load('predictor/ml_model/model.pkl')


def home(request):

    prediction = None
    error = None

    if request.method == 'POST':

        try:

            # Get form data
            area = float(request.POST.get('sqft'))
            bedrooms = int(request.POST.get('bedrooms'))
            latitude = float(request.POST.get('latitude'))
            longitude = float(request.POST.get('longitude'))

            # Create dataframe
            input_data = pd.DataFrame(
                [[area, bedrooms, latitude, longitude]],
                columns=[
                    'Area',
                    'No. of Bedrooms',
                    'Latitude',
                    'Longitude'
                ]
            )

            # Predict
            result = model.predict(input_data)

            # Format prediction
            prediction = "{:,.0f}".format(result[0])

            # Save to database
            Prediction.objects.create(
                area=area,
                bedrooms=bedrooms,
                latitude=latitude,
                longitude=longitude,
                predicted_price=prediction
            )

        except Exception as e:

            error = str(e)
            print(error)

    return render(request, 'home.html', {
        'prediction': prediction,
        'error': error
    })


def history(request):

    predictions = Prediction.objects.all().order_by('-created_at')

    return render(request, 'history.html', {
        'predictions': predictions
    })