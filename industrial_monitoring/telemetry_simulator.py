
import time, random, requests, os, json

URL = os.getenv('TARGET_URL', 'http://localhost:8000/api/telemetry')

def send_once(device_id='sim-1'):
    payload = {
        'device_id': device_id,
        'timestamp': int(time.time()),
        'temperature': round(30 + random.random()*20, 2),
        'vibration': round(random.random()*0.5, 3)
    }
    try:
        r = requests.post(URL, json=payload, timeout=3)
        print('sent', payload, r.status_code, r.text)
    except Exception as e:
        print('err', e)

if __name__=='__main__':
    for i in range(20):
        send_once(device_id=f'sim-{i%3}')
        time.sleep(0.5)
