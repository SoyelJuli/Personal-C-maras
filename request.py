import requests
import ffmpeg

def post_request(token: str):
  post_request = requests.post('https://web.smarthome.personal.com.ar/bffapi/smart-home/hualai/device/get-replay-url',
                              headers = {'sec-ch-ua-platform': '"Windows"',
                                        'Referer': 'https://web.smarthome.personal.com.ar/actividad?dispositivo=E4AAECB9C06E,E4AAECB9A86C,E4AAECBB1ADA,E4AAECBB3135&# fecha=1777777200000',
                                        'H-AccessToken': token,
                                        'sec-ch-ua': '"Chromium";v="148",'
                                        ' "Google Chrome";v="148", "Not/A)Brand";v="99"',
                                        'sec-ch-ua-mobile': '?0',
                                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
                                        'DNT': '1',
                                        'Content-Type': 'application/json'},
                              data={"device_mac":"E4AAECB9C06E",
                                    "beginTimeStamp":1777863575000,
                                    "format":"dash",
                                    "endTimeStamp":1777863604000,
                                    "request_id":"SH|# web|4.9|0034y00002czT7rAAE|web_a8d9dc90-33e8-462a-a408-a3993fbd28fd|75267156-d119-4c93-a5bf-5add9369bf06",
                                    "terminal_id":"web_a8d9dc90-33e8-462a-a408-a3993fbd28fd","phone_id":"web_a8d9dc90-33e8-462a-a408-a3993fbd28fd"})
  return post_request  

def get_request(token: str):
  # Podría añadir un argumento más para que sea el nombre del archivo a guardar
  # Debería añadir los casos de los diferentes códigos, primero voy a asumir que es una buena respuesta.

#  headers = {
#    'Accept': '*/*',
#    'Accept-Language': 'es-US,es-419;q=0.9,es;q=0.8',
#    'Connection': 'keep-alive',
#    'DNT': '1',
#    'Origin': 'https://web.smarthome.personal.com.ar',
#    'Referer': 'https://web.smarthome.personal.com.ar/',
#    'Sec-Fetch-Dest': 'empty',
#    'Sec-Fetch-Mode': 'cors',
#    'Sec-Fetch-Site': 'cross-site',
#    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
#    'sec-ch-ua': '"Chromium";v="148", "Google Chrome";v="148", "Not/A)Brand";v="99"',
#    'sec-ch-ua-mobile': '?0',
#    'sec-ch-ua-platform': '"Windows"',
#  }

# Debería añadir un bloque try except
  video_url = post_request(token)
  ffmpeg.input(video_url.json()['data']['play_url']).output("demo.mp4", vcodec="copy", acodec="copy").overwrite_output().run() 
# Debería añadir alguna forma de que sea dinámico el nombre del clip

  # requests.get(video_url.json()['data']['play_url'], headers=headers)