"""Smoke-test the built-in MCP server of a trusted FoxStudio macOS app."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
if len(sys.argv) != 2:
    raise SystemExit('Usage: python3 check-mcp.py /path/to/FoxStudio.app')
binary = Path(sys.argv[1]).resolve()/'Contents/Helpers/foxstudio-workstation'
messages=[
    dict(id=1,method='initialize',params=dict(protocolVersion='2025-11-25',
         capabilities={},clientInfo=dict(name='docs-example',version='1'))),
    dict(method='notifications/initialized'),
    dict(id=2,method='tools/list',params={}),
    dict(id=3,method='tools/call',params=dict(name='text_stats',arguments=dict(text='One two')))]
with tempfile.TemporaryDirectory() as d:
    p=subprocess.run([binary,'mcp-builtin'],cwd=d,env=dict(HOME=d,TMPDIR=d,PATH='/usr/bin:/bin'),
        input=''.join(json.dumps(dict(jsonrpc='2.0',**m))+'\n' for m in messages),
        capture_output=True,text=True,timeout=10,check=True)
out=[json.loads(line) for line in p.stdout.splitlines()]
assert [r['id'] for r in out]==[1,2,3]
assert out[0]['result']['protocolVersion']=='2025-11-25'
assert any(t['name']=='text_stats' for t in out[1]['result']['tools'])
assert not out[2]['result']['isError']
assert json.loads(out[2]['result']['content'][0]['text'])['words']==2
print('PASS: initialized, listed text_stats, counted two words.')
