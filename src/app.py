from flask import Flask

from src.api import API


app = Flask(__name__)

APIFunc = API()


@app.route("/")
def default():
    ...

@app.route("/<string:location>/yesterday")
def yesterday_route(location: str):
    return APIFunc.get_yesterday(location)

@app.route("/<string:location>/last/<int:days>")
def last_days_route(location: str, days: int):
    ...
@app.route("/<string:location>/today")
def today_route(location: str):
    ...
@app.route("/<string:location>/tomorrow")
def tomorrow_route(location: str):
    ...
@app.route("/<string:location>/next/<int:days>")
def next_days_route(location: str, days: int):
    ...

@app.route("/<string:location>/") # forcast
def forcast(location: str):
    ...
@app.route("/<string:location>/<string:date01>/<string:date02>")
def time_range(location: str, date01: str, date02: str):
    ...



# location/last/<int:days>
# location/yesterday
# location/today
# location/tomorrow
# location/next/<int:days>


# location/ -> forcast 
# location/<string:date01>/<string:date02>