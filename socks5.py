"""Minimal SOCKS5 client with username/password auth (RFC 1928 / RFC 1929).

Stdlib only. Works with any ProxyPerk SOCKS5 endpoint (dedicated or shared).

Usage:
    python3 socks5.py http://example.com
"""
import socket
import ssl
import sys

PROXY_HOST = "gate.proxyperk.com"   # placeholder
PROXY_PORT = 1080                   # placeholder
PROXY_USER = "USERNAME"             # placeholder
PROXY_PASS = "PASSWORD"             # placeholder


def recv_exactly(sock, n):
    buf = b""
    while len(buf) < n:
        chunk = sock.recv(n - len(buf))
        if not chunk:
            raise ConnectionError("proxy closed the connection")
        buf += chunk
    return buf


def connect(url):
    host, port = url.split("://", 1)[1].split("/", 1)[0].split(":", 1)[:2]
    port = int(port) if port else 443

    sock = socket.create_connection((PROXY_HOST, PROXY_PORT), timeout=15)

    # greeting: one method, username/password (0x02)
    sock.sendall(b"\x05\x01\x02")
    if recv_exactly(sock, 2) != b"\x05\x02":
        raise ConnectionError("proxy requires a different auth method")

    user, pwd = PROXY_USER.encode(), PROXY_PASS.encode()
    sock.sendall(b"\x01" + bytes([len(user)]) + user + bytes([len(pwd)]) + pwd)
    if recv_exactly(sock, 2)[1] != 0x00:
        raise ConnectionError("authentication failed")

    # connect request, domain name (0x03)
    host_b = host.encode()
    sock.sendall(b"\x05\x01\x00\x03" + bytes([len(host_b)]) + host_b + port.to_bytes(2, "big"))
    reply = recv_exactly(sock, 4)
    if reply[1] != 0x00:
        raise ConnectionError("proxy refused the connection")
    atyp = reply[3]
    if atyp == 0x01:
        recv_exactly(sock, 4 + 2)
    elif atyp == 0x03:
        ln = recv_exactly(sock, 1)[0]
        recv_exactly(sock, ln + 2)
    elif atyp == 0x04:
        recv_exactly(sock, 16 + 2)
    return sock


def fetch(url):
    sock = connect(url)
    ctx = ssl.create_default_context()
    tls = ctx.wrap_socket(sock, server_hostname=url.split("://", 1)[1].split("/", 1)[0].split(":", 1)[0])
    tls.sendall(f"GET / HTTP/1.1\r\nHost: {url.split('/')[2]}\r\nConnection: close\r\n\r\n".encode())
    data = b""
    while True:
        chunk = tls.recv(4096)
        if not chunk:
            break
        data += chunk
    return data


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "https://example.com"
    print(fetch(target).decode("utf-8", "replace")[:400])
