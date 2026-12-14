import socket, json, sys
def call(cmd, params=None, timeout=600):
    s = socket.create_connection(('127.0.0.1', 1999), timeout=timeout)
    s.sendall(json.dumps({'type': cmd, 'params': params or {}}).encode())
    buf = b''
    while True:
        chunk = s.recv(65536)
        if not chunk: break
        buf += chunk
        try: r = json.loads(buf.decode()); break
        except ValueError: continue
    s.close(); return r
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'py':
        print(json.dumps(call('execute_rhinoscript_python_code', {'code': open(sys.argv[2]).read()}), indent=1)[:6000])
    else:
        print(json.dumps(call(cmd), indent=1)[:4000])
