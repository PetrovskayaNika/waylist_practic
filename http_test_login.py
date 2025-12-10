import requests

s = requests.Session()
url = 'http://127.0.0.1:5000/login'
# try driver
r = s.post(url, data={'username':'driver1','password':'pass','role':'driver'})
print('status', r.status_code)
print('redirected to', r.url)
print('contains dashboard?', 'Панель водителя' in r.text or 'driver' in r.text)
# try dispatcher
s2 = requests.Session()
r2 = s2.post(url, data={'username':'dispatcher','password':'pass','role':'dispatcher'})
print('dispatcher status', r2.status_code, 'redirected to', r2.url)
print('contains dispatcher text?', 'Панель диспетчера' in r2.text or 'dispatcher' in r2.text)
