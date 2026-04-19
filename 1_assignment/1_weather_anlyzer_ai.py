from typing import Any

class WeatherAnalyzer:
    FIELDS = ('temp', 'humidity', 'pm25')

    def __init__(self, data: list[dict[str, Any]]):
        self._data = data

    def get_city_avg(self, city: str) -> dict[str, float]:
        city_data = [d for d in self._data if d['city'] == city]
        if not city_data:
            raise ValueError(f"도시 '{city}'의 데이터가 없습니다")
        n = len(city_data)
        return {f: round(sum(d[f] for d in city_data) / n, 2) for f in self.FIELDS}

    def get_good_air_days(self, threshold: float = 30.0) -> list[dict]:
        return [d for d in self._data if d['pm25'] <= threshold]

    def summary(self) -> dict[str, dict[str, float]]:
        cities = {d['city'] for d in self._data}
        return {city: self.get_city_avg(city) for city in sorted(cities)}

    def __repr__(self) -> str:
        return f"WeatherAnalyzer({len(self._data)}건, 도시: {sorted({d['city'] for d in self._data})})"
    
if __name__ == "__main__":
    weather_data = [
        {"city": "서울", "date": "2026-04-01", "temp": 15.2, "humidity": 45, "pm25": 32.1},
        {"city": "서울", "date": "2026-04-02", "temp": 18.5, "humidity": 52, "pm25": 28.7},
        {"city": "부산", "date": "2026-04-01", "temp": 17.8, "humidity": 61, "pm25": 22.3},
        {"city": "부산", "date": "2026-04-02", "temp": 20.1, "humidity": 58, "pm25": 19.5},
    ]
    weather_analyzer = WeatherAnalyzer(weather_data)
    weather_analyzer.__repr__()
