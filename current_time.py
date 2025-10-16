"""
This script is used to display the current time.
"""
from datetime import datetime
time = datetime.now()
print(time.strftime("%H:%M:%S"))
