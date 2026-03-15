import requests as rq
API_KEY ="cecec8518b91e815e33be1c287ae0715"
cityName="Delhi"

def weatherAPI():
    try:
        response = rq.get(f'https://api.openweathermap.org/data/2.5/weather?q={cityName}&appid={API_KEY}')
        data = response.json()
        print(data)
    except Exception as e:
        print(e)

        
        
    