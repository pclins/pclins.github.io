"""Capture local full-page layouts with Chrome, websocket-client and Pillow."""
import base64
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

import websocket
from PIL import Image, ImageChops

chrome = os.getenv('CHROME') or shutil.which('google-chrome') or '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
baseline = Path(sys.argv[2]) if len(sys.argv) > 2 else None
if baseline and out.resolve() == baseline.resolve():
    sys.exit("Choose an output directory separate from the baseline.")
failures = []


def call(method, **params):
    ws.send(json.dumps(dict(id=1, method=method, params=params)))
    while True:
        reply = json.loads(ws.recv())
        if reply.get('id') == 1:
            if 'error' in reply:
                raise RuntimeError(reply['error'])
            return reply['result']


def evaluate(expression):
    response = call('Runtime.evaluate', expression=expression, awaitPromise=True, returnByValue=True)
    if 'exceptionDetails' in response:
        raise RuntimeError(response['exceptionDetails'])
    return response['result'].get('value')


def check(theme, width, height):
    call('Emulation.setDeviceMetricsOverride', width=width, height=height, deviceScaleFactor=1, mobile=False)
    url = Path('index.html').resolve().as_uri() + '?theme=' + theme
    call('Page.navigate', url=url)
    for _ in range(100):
        if evaluate('location.href === ' + json.dumps(url) + ' && document.readyState === "complete"'):
            break
        time.sleep(.05)
    else:
        raise TimeoutError(url)
    styles = evaluate('Array.from(document.styleSheets, s => s.href)')
    for name in ['base', theme]:
        if not any(href and href.endswith(f'/{name}.css') for href in styles):
            raise RuntimeError(f'Missing stylesheet: {name}')
    evaluate('Promise.all([document.fonts.ready,document.querySelector(".portrait").decode()]).then(()=>true)')
    for state in ['closed', 'open']:
        if state == 'open':
            evaluate('document.querySelectorAll("details").forEach(d => d.open = true)')
        name = f'{theme}-{width}-{state}.png'
        if evaluate('document.documentElement.scrollWidth > innerWidth'):
            failures.append(name + ' overflow')
        data = call('Page.captureScreenshot', captureBeyondViewport=True, format='png')
        path = out / name
        path.write_bytes(base64.b64decode(data['data']))
        if baseline:
            with Image.open(path) as a, Image.open(baseline / name) as b:
                if a.size != b.size or ImageChops.difference(a.convert('RGB'), b.convert('RGB')).getbbox():
                    failures.append(name + ' changed')
    print(theme, width, flush=True)


with tempfile.TemporaryDirectory() as profile:
    proc = subprocess.Popen([chrome, '--headless', '--no-first-run', '--disable-gpu',
                             '--user-data-dir='+profile, '--remote-debugging-port=0', 'about:blank'],
                            stderr=subprocess.DEVNULL)
    try:
        portfile = Path(profile) / 'DevToolsActivePort'
        for _ in range(100):
            if portfile.exists():
                break
            time.sleep(.1)
        port = portfile.read_text().splitlines()[0]
        with urllib.request.urlopen(f'http://127.0.0.1:{port}/json/list') as response:
            page = next(p for p in json.load(response) if p['type'] == 'page')
        ws = websocket.create_connection(page['webSocketDebuggerUrl'], suppress_origin=True, timeout=20)
        for css in sorted(Path('css').glob('*.css')):
            if css.stem != 'base':
                for size in [(390,844), (768,1024), (1440,900)]:
                    check(css.stem, *size)
        ws.close()
    finally:
        proc.terminate()
        proc.wait()
if failures:
    sys.exit('\n'.join(failures))
