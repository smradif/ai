from observer import TVObserver, PhoneObserver, WeatherStation

def handle_observer():
    weather_station = WeatherStation()
    tv_observer = TVObserver()
    phone_observer = PhoneObserver()
    
    weather_station.add_observer(tv_observer)
    weather_station.add_observer(phone_observer)
    weather_station.set_weather('Showers')
    weather_station.notify_observers()
    
    
if __name__ == "__main__":
    handle_observer()