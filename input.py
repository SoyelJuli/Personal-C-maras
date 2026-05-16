import time
import datetime

def user_input():
  while True:
    print("Input a timestamp using the following format:")
    print("YYYY/MM/DD/HH/MM/SS")  # Prueba 2026/05/09/23/30/00

    beginTime = input("Begin at: ")
    begin_state = requeriments_input(beginTime)
    if not begin_state: # Sigo en el ciclo si no se ingresa un buen input
      continue

    endTime = input("End at: ")
    end_state = requeriments_input(endTime)
    if not end_state: # Sigo en el ciclo si no se ingresa un buen input
      continue
    break
  
  print(f"begin: {beginTime}")    # Debugging
  print(f"end: {endTime}\n")
  print(convert_time(beginTime))
  print(convert_time(endTime))

def requeriments_input(time: str):
  length = len(time)  
  if length != 19:
    print("Follow the EXACT structure: \n YYYY/MM/DD/HH/MM/SS")
    return False
  
  time_filtered = time.replace("/","")
  new_length = len(time_filtered)

  sec = int(time_filtered[new_length-2:])
  min = int(time_filtered[new_length-4:new_length-2])  # Debería haber una forma más elegante de hacerlo
  hour = int(time_filtered[new_length-6:new_length-4])
  day = int(time_filtered[new_length-8:new_length-6])
  month = int(time_filtered[new_length-10:new_length-8])
  year = int(time_filtered[:4])

  if not( 0 <= sec < 60) or not (0 <= min < 60) or not (0 <= hour < 60):
    print("Invalid time, must be between 0 and 60")
    return False
  elif not (0 < day < 31):
    print("Invalid day")
    return False
  elif not (0 < month < 12):
    print("Invalid month")
    return False
  elif not (1970 <= year <= 2026):
    print("Invalid year")
    return False
  return True

def convert_time(timestamp: str):
  time_filtered = timestamp.replace("/","")
  new_length = len(time_filtered)

  sec = int(time_filtered[new_length-2:])
  min = int(time_filtered[new_length-4:new_length-2])  # Debería haber una forma más elegante de hacerlo
  hour = int(time_filtered[new_length-6:new_length-4])
  day = int(time_filtered[new_length-8:new_length-6])
  month = int(time_filtered[new_length-10:new_length-8])
  year = int(time_filtered[:4])

  date = datetime.datetime(year, month, day, hour, min, sec)
  unix_time = time.mktime(date.timetuple())
  return unix_time

user_input()

