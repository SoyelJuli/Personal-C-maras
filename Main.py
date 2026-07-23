import input_module
import request
from time import sleep
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor,wait



if __name__ == '__main__':

  input_tuple = input_module.user_input()
  first = input_tuple[0]
  second = input_tuple[1]
  number_of_clips = int((second - first)/25000)
  token = input("Input your token: ")
  camara = input_module.select_camera()

  with ThreadPoolExecutor(max_workers=6) as executor:
    for i in range(number_of_clips-1):
      # Los nombres son dinámicos con el tiempo aproximadamente
      moment = datetime.fromtimestamp(first/1000+i*25-3600*3).strftime('%Y-%m-%d %H:%M:%S') 

      executor.submit(request.get_request, token, first+i*25000, first+(i+1)*25000, moment, camara)

  print("IT HAS FINISHED")

