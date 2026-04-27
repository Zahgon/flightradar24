from .helpers import *
import time

class Api:
    """Flight Radar 24 API"""
    balanceJsonUrl = 'https://www.flightradar24.com/balance.json'
    balanceUrl = None
    baseUrl = 'https://www.flightradar24.com'
    apiUrl = 'https://api.flightradar24.com/common/v1'
    liveDataUrl = 'https://data-live.flightradar24.com'
    metaDataEndPoints = {'airports': '/_json/airports.php', 'airlines': '/_json/airlines.php', 'zones': '/js/zones.js.php'}
    realTimeDataEndPoints = {'flight': '/flight/list.json?&fetchBy=flight&page=1&limit=25&query=', 'flights': '/zones/fcgi/feed.js?faa=1&mlat=1&flarm=1&adsb=1&gnd=1&air=1&vehicles=1&estimated=1&gliders=1&stats=1&maxage=14400&airline=!'}

    def __init__(self, proxies=None):
        pass

    def get_airports(self):
        pass

    def get_airlines(self):
        pass

    def get_flights(self, airline):
        pass

    def get_flight(self, flight_id):
        pass

    def get_zones(self):
        pass
