from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "6a7449b9c82ccd533251fc407e7bbd95"

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/getweather", methods=["GET", "POST"])
def weather():

    city = request.form.get("city", "").strip()

    if city == "":
        city = "Chennai"

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            return render_template("index.html",
                                   error=data.get("message", "City not found"))

        weather = {
            "location": data["name"],
            "country": data["sys"]["country"],
            "temp": f'{data["main"]["temp"]} °C',
            "humidity": f'{data["main"]["humidity"]}%',
            "pressure": f'{data["main"]["pressure"]} hPa',
            "condition": data["weather"][0]["main"],
            "description": data["weather"][0]["description"].title(),
            "wind": f'{data["wind"]["speed"]} m/s',
            "icon": f'https://openweathermap.org/img/wn/{data["weather"][0]["icon"]}@2x.png'
        }

        return render_template("index.html", data=weather)

    except Exception as e:
        return render_template("index.html", error=str(e))


if __name__ == "__main__":
    app.run(debug=True)