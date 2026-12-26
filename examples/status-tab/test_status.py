"""Portable Unix smoke test with a mock host; no install and no model access."""
import json, os, socket, subprocess, sys, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as d, socket.socket(socket.AF_UNIX) as server:
    addr = d + '/s'; server.bind(addr); server.listen(); server.settimeout(4)
    env = dict(os.environ, FOXSTUDIO_IPC_ENDPOINT=addr,
               FOXSTUDIO_EXTENSION_ID='sample-status', FOXSTUDIO_EXTENSION_API_VERSION='1.0',
               FOXSTUDIO_EXTENSION_PROTOCOL_VERSION='1')
    child = subprocess.Popen([sys.executable, Path(__file__).with_name('status.py')],env=env)
    try:
        conn,_ = server.accept(); conn.settimeout(4)
        with conn, conn.makefile('rb') as src:
            read=lambda:json.loads(src.readline())
            def send(**v):
                conn.sendall((json.dumps(dict(jsonrpc='2.0',**v))+'\n').encode())
            init=read(); assert init['method']=='initialize'
            send(id=1,result=dict(extensionId='sample-status'))
            assert read()['method']=='workspace.register'
            send(id=2,result=dict(accepted=True))
            send(method='workspace.event',params={'event':{'type':'click','target':'check'}})
            update=read(); assert update['method']=='workspace.update'
            assert update['params']['view']['children'][1]['text']=='Checks: 1'
            send(method='shutdown'); assert child.wait(3)==0
    finally:
        if child.poll() is None: child.kill(); child.wait()
print('PASS: initialize, register, click, view update, shutdown')
