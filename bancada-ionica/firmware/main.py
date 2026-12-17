# Bancada do propulsor iónico / Ionic thruster test bench — Raspberry Pi Pico W (MicroPython)
# PT: Mede impulso (HX711), tensão nos emissores (divisor) e corrente (shunt).
#     Cria a rede WiFi "bancada-ion"; abre http://192.168.4.1 no portátil ou telemóvel.
# EN: Measures thrust (HX711), emitter voltage (divider) and current (shunt).
#     Creates the WiFi network "bancada-ion"; open http://192.168.4.1 on a laptop or phone.

import network, socket, time, json, machine
from machine import Pin, ADC

SSID = 'bancada-ion'
PASS = 'muda-esta-senha'     # mínimo 8 caracteres / at least 8 characters
K_HV = 10001.0               # (300 MΩ + 30 kΩ) / 30 kΩ
R_SHUNT = 1000.0             # ohm
AREA = 0.20 * 0.09           # m², secção da conduta / duct cross-section
G = 9.80665                  # 1 g = 9,80665 mN

dt = Pin(16, Pin.IN, Pin.PULL_UP)
sck = Pin(17, Pin.OUT, value=0)
adc_v = ADC(26)
adc_i = ADC(27)

try:
    with open('cal.json') as f:
        offset, scale = json.load(f)
except Exception:
    offset, scale = 0.0, 1.0   # calibra antes de medir / calibrate before measuring

def save():
    with open('cal.json', 'w') as f:
        json.dump([offset, scale], f)

def hx_raw():
    t = time.ticks_ms()
    while dt.value():
        if time.ticks_diff(time.ticks_ms(), t) > 300:
            return None
    st = machine.disable_irq()
    v = 0
    for _ in range(24):
        sck.value(1)
        v = (v << 1) | dt.value()
        sck.value(0)
    sck.value(1); sck.value(0)        # 25.º impulso: canal A, ganho 128 / 25th pulse: channel A, gain 128
    machine.enable_irq(st)
    if v & 0x800000:
        v -= 0x1000000
    return v

def hx_avg(n=4):
    s = k = 0
    for _ in range(n):
        r = hx_raw()
        if r is not None:
            s += r; k += 1
    return s / k if k else None

def adc_avg(a, n=64):
    s = 0
    for _ in range(n):
        s += a.read_u16()
    return s / n * 3.3 / 65535

def measure():
    r = hx_avg()
    g = (r - offset) / scale if r is not None else None
    kv = adc_avg(adc_v) * K_HV / 1000
    ma = adc_avg(adc_i) / R_SHUNT * 1000
    mn = g * G if g is not None else None
    w = kv * ma                        # kV × mA = W
    return {'t': time.ticks_ms(), 'g': g, 'mN': mn, 'kV': kv, 'mA': ma, 'W': w,
            'mN_W': mn / w if (mn is not None and w > 0.05) else None,
            'N_m2': mn / 1000 / AREA if mn is not None else None}

PAGE = r"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width">
<title>Bancada iónica</title>
<style>body{font:16px sans-serif;margin:16px;background:#141517;color:#eee}
.g{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}b{font-size:30px;display:block}
button,input{font-size:16px;padding:10px;margin:4px 0}textarea{width:100%;height:180px;font:13px monospace}</style>
<div class=g><div><b id=kV>-</b>kV</div><div><b id=mA>-</b>mA</div><div><b id=mN>-</b>mN</div>
<div><b id=W>-</b>W</div><div><b id=mN_W>-</b>mN/W</div><div><b id=N_m2>-</b>N/m²</div></div>
<p><button onclick="fetch('/tare')">Tara</button>
<input id=cg value=85 size=4> g <button onclick="fetch('/cal?g='+cg.value)">Calibrar</button>
<button id=rb onclick="rec=!rec;rb.textContent=rec?'Parar registo':'Registar'">Registar</button></p>
<textarea id=log>t_ms,kV,mA,mN,W</textarea>
<script>let rec=false;const f=x=>x==null?'-':x.toFixed(2);
setInterval(async()=>{try{const d=await(await fetch('/d')).json();
for(const k of['kV','mA','mN','W','mN_W','N_m2'])document.getElementById(k).textContent=f(d[k]);
if(rec)log.value+='\n'+[d.t,d.kV,d.mA,d.mN,d.W].map(f).join(',')}catch(e){}},1000)
""" + "</scr" + "ipt>"

ap = network.WLAN(network.AP_IF)
ap.config(essid=SSID, password=PASS)
ap.active(True)
while not ap.active():
    time.sleep(0.1)
print('Liga-te a', SSID, 'e abre http://' + ap.ifconfig()[0])

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('0.0.0.0', 80))
s.listen(2)

while True:
    c, _ = s.accept()
    try:
        req = c.recv(512).decode()
        path = req.split(' ')[1] if ' ' in req else '/'
        ctype = 'application/json'
        if path.startswith('/d'):
            body = json.dumps(measure())
        elif path.startswith('/tare'):
            r = hx_avg(10)
            if r is not None:
                offset = r; save()
            body = '{"ok":true}'
        elif path.startswith('/cal'):
            g = float(path.split('g=')[1])
            r = hx_avg(10)
            if r is not None and g > 0:
                scale = (r - offset) / g; save()
            body = '{"ok":true}'
        else:
            body, ctype = PAGE, 'text/html; charset=utf-8'
        c.send(('HTTP/1.0 200 OK\r\nContent-Type: %s\r\n\r\n' % ctype).encode())
        c.send(body.encode())
    except Exception as e:
        print('erro:', e)
    finally:
        c.close()
