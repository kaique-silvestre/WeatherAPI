from flask import Flask, render_template
from redis import Redis
import json
from src.api import API


app = Flask(__name__)

r = Redis(host="localhost", port=6379, decode_responses=True)

APIFunc = API()


@app.route("/")
def default():
    ...


# GET LAST DAYS WITH CUSTOM USER INPUT
@app.route("/<string:location>/last/<int:days>")
def last_days_route(location: str, days: int):
    return APIFunc.get_shortcut(location, f"last{days}days")


# GET YESTERDAY
@app.route("/<string:location>/yesterday")
def yesterday_route(location: str):
    weatherdata = APIFunc.get_shortcut(location, "yesterday")
    return render_template("one_day_model.html", dictionary=weatherdata)



# GET TODAY  
@app.route("/<string:location>/today")
def today_route(location: str):

    if r.get(location) is None:
        weatherdata = APIFunc.get_shortcut(location, "today")
        r.set(name=location, value=json.dumps(weatherdata), ex=20)
    else:
        weatherdata = json.loads(r.get(location))
    # key = weatherdata["resolvedAddress"]
    print(r.keys())
    return render_template("one_day_model.html", dictionary=weatherdata)


# GET TOMORROW
@app.route("/<string:location>/tomorrow")
def tomorrow_route(location: str):
    weatherdata = APIFunc.get_shortcut(location, "tomorrow")
    return render_template("one_day_model.html", dictionary=weatherdata)


# GET NEXT DAYS WITH CUSTOM USER INPUT
@app.route("/<string:location>/next/<int:days>")
def next_days_route(location: str, days: int):
    return APIFunc.get_shortcut(location, f"next{days}days")


# GET FORCAST FOR THE NEXT 5 DAYS
# @app.route("/<string:location>/") # forcast
# def forcast(location: str):
#    weatherdata =  APIFunc.get_shortcut(location, "next5days")
#    return render_template("more_than_one.html", dictionary=weatherdata["days"])


# GET CUSTOM RANGE 
@app.route("/<string:location>/<string:date01>/<string:date02>")
def time_range(location: str, date01: str, date02: str):
    return APIFunc.get_date_range(location, date01, date02)

# GET A SINGLE DAY
@app.route("/<string:location>/<string:data>")
def single_day(location: str, data: str):
    return APIFunc.get_shortcut(location, data)

r.close()