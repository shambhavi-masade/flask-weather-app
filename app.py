from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None

    if request.method == 'POST':
        city = request.form.get('city')
        api_key = "efa58dfc6dd66338f422969b01396fee"
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={api_key}"

        response = requests.get(url).json()

        if response.get('cod') == 200:
            weather_data = {
                'city': city,
                'temperature': round(response['main']['temp']),
                'description': response['weather'][0]['description'].capitalize(),
                'icon': response['weather'][0]['icon'],
                'humidity': response['main']['humidity'],
                'wind_speed': response['wind']['speed'],
                'country': response['sys']['country']
            }
        else:
            weather_data = {'error': 'City not found!'}

    return render_template('index.html', weather=weather_data)

if __name__ == '__main__':
    app.run(debug=True)
