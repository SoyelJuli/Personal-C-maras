import requests
import ffmpeg

def post_request(token: str,begin: int, end: int):
  post_request = requests.post('https://web.smarthome.personal.com.ar/bffapi/smart-home/hualai/device/get-replay-url',
                              headers= {'sec-ch-ua-platform': '"Windows"',
                                        'Referer': 'https://web.smarthome.personal.com.ar/actividad?dispositivo=E4AAECB9C06E,E4AAECB9A86C,E4AAECBB1ADA,E4AAECBB3135&# fecha=1777777200000',
                                        'H-AccessToken': token,
                                        'sec-ch-ua': '"Chromium";v="148",'
                                        ' "Google Chrome";v="148", "Not/A)Brand";v="99"',
                                        'sec-ch-ua-mobile': '?0',
                                        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36',
                                        'DNT': '1',
                                        'Content-Type': 'application/json'},
                              json={"device_mac":"E4AAECB9C06E",
                                    "beginTimeStamp":begin,
                                    "format":"dash",
                                    "endTimeStamp":end,
                                    "request_id":"SH|# web|4.9|0034y00002czT7rAAE|web_a8d9dc90-33e8-462a-a408-a3993fbd28fd|75267156-d119-4c93-a5bf-5add9369bf06",
                                    "terminal_id":"web_a8d9dc90-33e8-462a-a408-a3993fbd28fd","phone_id":"web_a8d9dc90-33e8-462a-a408-a3993fbd28fd"})
  return post_request  


def get_request(token: str, begin: int, end: int, name: str):
  # 1- Podría añadir un argumento más para que sea el nombre del archivo a guardar
  # 3- Debería añadir un bloque try except
  # 4- Añadir caso en que se descarga una parte del clip y luego se corta (ffmpeg.Error) y anotarlo en un log.
  # 5- Espero 5 segundos y vuelvo a intentar descargar este mismo clip. Si falla 3 veces seguidas, recién ahí lo abandono y lo anoto en un log.

  # 2- Debería añadir los casos de los diferentes códigos, primero voy a asumir que es una buena respuesta.
  
  # Código que pasa con mal token: <Response [401]>

  video_url = post_request(token, begin, end)
  ffmpeg.input(video_url.json()['data']['play_url'],threads=8).output(f"../videos/{name}.mkv", vcodec="copy", acodec="copy").overwrite_output().run(quiet=True) 
