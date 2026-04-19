from typing import Any

class WeatherAnalyzer:
    def __init__(self, list_input: list[dict[str, Any]]):
        self._list_input = list_input

    def get_city_avg(self, city: str) -> dict[str, float]:
        city_data = [d for d in self._list_input if d['city'] == city]
        # print(f"city_data: {city_data}")
        n = len(city_data)
        # print(n)
        results = {
                    'temp': sum(d['temp'] for d in city_data) / n
                ,
                    'humidity': sum(d['humidity'] for d in city_data) / n
                ,
                    'pm25': sum(d['pm25'] for d in city_data) / n
        }
            
        
        print(results)
        return results
    
    def get_good_air_days(self, threshold: float = 30.0) -> list[dict]:
        results = [item for item in self._list_input if item['pm25'] <= threshold]
        print(results)
        return results
    
    def summary(self) -> dict[str, dict[str, float]]:
        cities = set(d['city'] for d in self._list_input)
        # print(cities)
        results = {
            item: self.get_city_avg(item)
            for item in cities
        }
        print(results)
        return results
    

if __name__ == "__main__":
    weather_data = [
        {"city": "서울", "date": "2026-04-01", "temp": 15.2, "humidity": 45, "pm25": 32.1},
        {"city": "서울", "date": "2026-04-02", "temp": 18.5, "humidity": 52, "pm25": 28.7},
        {"city": "부산", "date": "2026-04-01", "temp": 17.8, "humidity": 61, "pm25": 22.3},
        {"city": "부산", "date": "2026-04-02", "temp": 20.1, "humidity": 58, "pm25": 19.5},
    ]
    weather_analyzer = WeatherAnalyzer(weather_data)
    weather_analyzer.get_city_avg('부산')
    weather_analyzer.get_good_air_days(20)
    weather_analyzer.summary()
