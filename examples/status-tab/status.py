#!/usr/bin/env python3
"""Developer sample for macOS. No model, network or filesystem broker needed."""
import json
import os
import socket
import time

def main():
    sock = socket.socket(socket.AF_UNIX)
    for attempt in range(50):
        try:
            sock.connect(os.environ['FOXSTUDIO_IPC_ENDPOINT'])
            break
        except (ConnectionRefusedError, FileNotFoundError):
            if attempt == 49:
                raise
            time.sleep(.02)
    with sock, sock.makefile('rb') as wire:
        def send(key, method, params):
            msg = dict(jsonrpc='2.0', id=key, method=method, params=params)
            sock.sendall((json.dumps(msg) + '\n').encode())
        def view(n):
            return {'type':'column','children':[
                {'type':'heading','text':'Status tab'},
                {'type':'label','text':f'Checks: {n}'},
                {'type':'button','id':'check','label':'Run a check'}]}
        env = os.environ
        send(1, 'initialize', dict(extensionId=env['FOXSTUDIO_EXTENSION_ID'],
             apiVersion=env['FOXSTUDIO_EXTENSION_API_VERSION'],
             protocolVersion=env['FOXSTUDIO_EXTENSION_PROTOCOL_VERSION']))
        count, seq = 0, 3
        for line in wire:
            msg = json.loads(line)
            if 'error' in msg:
                raise RuntimeError(msg['error'])
            if msg.get('id') == 1 and 'result' in msg:
                if msg['result'].get('extensionId') != env['FOXSTUDIO_EXTENSION_ID']:
                    raise RuntimeError('Unexpected host acknowledgement')
                send(2, 'workspace.register', dict(workspaceId='main',
                     title='Status tab', icon='puzzle', view=view(count)))
            if msg.get('method') == 'shutdown':
                break
            if msg.get('method') == 'workspace.event':
                event = msg.get('params', {}).get('event', {})
                if event.get('type') == 'click' and event.get('target') == 'check':
                    count += 1
                    send(seq, 'workspace.update', dict(workspaceId='main',view=view(count)))
                    seq += 1

if __name__ == '__main__':
    main()
