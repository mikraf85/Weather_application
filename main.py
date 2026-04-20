from openweather_api import get_weather
from mysqldb import save_to_mysql, create_db_and_table
from excel_files import save_to_excel
from dashboard import render_dashboard

import time

create_db_and_table()

while True:
    weather = get_weather()
    save_to_excel([weather])
    save_to_mysql(weather)
    print("Pobieram i zapisuję dane")
    time.sleep(5)