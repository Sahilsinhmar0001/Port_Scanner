#!/usr/bin/env python3
"""Simple TCP port scanner.

Usage:
  python port_scanner.py target [-p 1-1024] [-t 100] [--timeout 0.5]
"""
from concurrent.futures import ThreadPoolExecutor, as_completed
import argparse
import socket
import sys


def parse_ports(s: str):
    ports = set()
    for part in s.split(','):
        part = part.strip()
        if '-' in part:
            a, b = part.split('-', 1)
            ports.update(range(int(a), int(b) + 1))
        else:
            ports.add(int(part))
    return sorted(p for p in ports if 1 <= p <= 65535)


def scan_port(host: str, port: int, timeout: float):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            try:
                service = socket.getservbyport(port)
            except OSError:
                service = ''
            return port, True, service
    except Exception:
        return port, False, ''


def scan_target(target: str, ports_str: str = '1-1024', threads: int = 100, timeout: float = 0.5):
    """Scan a target and return a list of open ports as dicts.

    Returns: [ { 'port': int, 'service': str }, ... ]
    """
    host = socket.gethostbyname(target)
    ports = parse_ports(ports_str)
    open_ports = []

    with ThreadPoolExecutor(max_workers=max(1, threads)) as ex:
        futures = {ex.submit(scan_port, host, p, timeout): p for p in ports}
        for fut in as_completed(futures):
            port, is_open, service = fut.result()
            if is_open:
                open_ports.append({'port': port, 'service': service})

    return sorted(open_ports, key=lambda x: x['port'])


def main():
    parser = argparse.ArgumentParser(description='Simple TCP port scanner')
    parser.add_argument('target', help='IP or hostname to scan')
    parser.add_argument('-p', '--ports', default='1-1024', help='Ports (e.g. 22,80,443 or 1-1024)')
    parser.add_argument('-t', '--threads', type=int, default=100, help='Number of worker threads')
    parser.add_argument('--timeout', type=float, default=0.5, help='Connect timeout in seconds')
    args = parser.parse_args()

    try:
        host = socket.gethostbyname(args.target)
    except Exception as e:
        print(f'Could not resolve target {args.target}: {e}')
        sys.exit(2)

    ports = parse_ports(args.ports)
    open_ports = []

    with ThreadPoolExecutor(max_workers=max(1, args.threads)) as ex:
        futures = {ex.submit(scan_port, host, p, args.timeout): p for p in ports}
        for fut in as_completed(futures):
            port, is_open, service = fut.result()
            if is_open:
                open_ports.append((port, service))
                print(f'{port}/tcp open {service}')

    if not open_ports:
        print('No open TCP ports found (in the scanned range).')


if __name__ == '__main__':
    main()
