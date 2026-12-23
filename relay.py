#!/usr/bin/env python3
# Skrip terminal untuk mengirim chat dan command ke server PowerNukkitX.
# Pakai: python3 relay.py [port]    (default 25599)
# Baris biasa dikirim sebagai chat, baris diawali "/" dijalankan sebagai command.
import getpass
import os
import socket
import sys

HOST = "127.0.0.1"


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 25599
    password = os.environ.get("RELAY_PASSWORD") or getpass.getpass("Password: ")

    try:
        sock = socket.create_connection((HOST, port), timeout=10)
    except OSError as e:
        print(f"Gagal terhubung ke {HOST}:{port} ({e}). Pastikan server sudah menyala.")
        return

    reader = sock.makefile("r", encoding="utf-8")

    def send(line):
        sock.sendall((line + "\n").encode("utf-8"))
        return reader.readline().strip()

    reply = send(password)
    if reply != "OK":
        print(reply or "Koneksi ditutup server.")
        sock.close()
        return

    print("Terhubung. Ketik pesan, atau awali dengan / untuk command. Ctrl+C untuk keluar.")
    try:
        while True:
            line = input("> ")
            if not line.strip():
                continue
            reply = send(line)
            if reply != "OK":
                print(reply or "Koneksi ditutup server.")
                break
    except (EOFError, KeyboardInterrupt):
        print()
    finally:
        sock.close()


if __name__ == "__main__":
    main()
