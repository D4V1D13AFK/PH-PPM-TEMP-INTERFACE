class StatsManager:
    def __init__(self):
        self.data = {
            "PH": self._init_sensor(),
            "PPM": self._init_sensor(),
            "TEMP": self._init_sensor()
        }

    def _init_sensor(self):
        return {
            "min": None,
            "max": None,
            "sum": 0,
            "count": 0,
            "current": 0
        }

    def update(self, new_data):
        for key, value in new_data.items():
            sensor = self.data[key]

            sensor["current"] = value
            sensor["sum"] += value
            sensor["count"] += 1

            if sensor["min"] is None or value < sensor["min"]:
                sensor["min"] = value

            if sensor["max"] is None or value > sensor["max"]:
                sensor["max"] = value

    def get_stats(self, key):
        sensor = self.data[key]

        if sensor["count"] == 0:
            return None

        return {
            "current": sensor["current"],
            "min": sensor["min"],
            "max": sensor["max"],
            "mean": sensor["sum"] / sensor["count"]
        }