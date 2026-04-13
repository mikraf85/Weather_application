import time
from services.openweather_api import get_weather
from services.excel_files import save_to_excel, read_excel

CITY = "Warszawa"
FILENAME = "weather_data.xlsx"

for _ in range(3):
    weather = get_weather(CITY)
    save_to_excel([weather], FILENAME)
    print("Pobrałem i zapisałem dane:")
    print(weather)
    time.sleep(5)

result = read_excel(FILENAME)
print("\nOstatnie dane z pliku Excel:")
print(result.tail())
