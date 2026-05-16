def user_input():
  while True:
    print("Input a timestamp using the following format:")
    print("YYYY/MM/DD/HH/MM/SS")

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
  print(f"end: {end_timeStamp}")

def requeriments_input(time: str):
  time_filtered = time.replace("/","")
  length = len(time_filtered)
  
  sec_beg = int(time_filtered[length-2:])
  min_beg = int(time_filtered[length-4:length-2])  # Debería haber una forma más elegante de hacerlo
  hour_beg = int(time_filtered[length-4:length-2])
  day_beg = int(time_filtered[length-6:length-4])
  month_beg = int(time_filtered[length-6:length-4])
  year_beg = int(time_filtered[:4])

  if length > 19:
    print("Follow the EXACT structure: \n YYYY/MM/DD/HH/MM/SS")
    return False
  elif 0 < sec_beg < 60 or 0 < min_beg < 60 or 0 < hour_beg < 60:
    print("Invalid time, must be between 0 and 60")
    return False
  elif 0 < day_beg < 31:
    print("Invalid day")
    return False
  elif 0 < month_beg < 12:
    print("Invalid month")
    return False
  elif 1970 < year_beg < 2026:
    print("Invalid year")
    return False
  return True

user_input()