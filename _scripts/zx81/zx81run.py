#!/usr/bin/env python3
"""Run a .p file in headless ZEsarUX (ZX81 ROM) and read the screen from memory."""
import os, socket, subprocess, sys, time

ZESARUX = os.environ.get("ZESARUX") or "zesarux"  # path to a headless ZEsarUX 13 build
INV = {}
_chars = " ??????????\"£$:?()><=+-*/;,."  # 0-27, graphics shown as '#'
SCREEN = {0: " "}
for c in range(1, 11): SCREEN[c] = "#"
for i, ch in enumerate('"£$:?()><=+-*/;,.', 11): SCREEN[i] = ch
for i, ch in enumerate("0123456789", 28): SCREEN[i] = ch
for i in range(26): SCREEN[38 + i] = chr(65 + i)
SCREEN[11] = '"'; SCREEN[12] = "£"; SCREEN[13] = "$"; SCREEN[14] = ":"; SCREEN[15] = "?"
SCREEN[16] = "("; SCREEN[17] = ")"; SCREEN[18] = ">"; SCREEN[19] = "<"; SCREEN[20] = "="
SCREEN[21] = "+"; SCREEN[22] = "-"; SCREEN[23] = "*"; SCREEN[24] = "/"; SCREEN[25] = ";"
SCREEN[26] = ","; SCREEN[27] = "."


class Emu:
    def __init__(self, port=10090, life=180, speed=800):
        self.port = port
        self.proc = subprocess.Popen(
            ["timeout", str(life), ZESARUX, "--noconfigfile", "--nowelcomemessage", "--quickexit",
             "--emulatorspeed", str(speed), "--machine", "ZX81", "--vo", "null", "--ao", "null",
             "--enable-remoteprotocol", "--remoteprotocol-port", str(port)],
            cwd=os.path.dirname(ZESARUX), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(40):
            try:
                self.s = socket.create_connection(("127.0.0.1", port), timeout=5)
                break
            except OSError:
                time.sleep(0.25)
        self.cmd("", 0.4)

    def cmd(self, c, wait=0.5):
        self.s.sendall((c + "\n").encode()); time.sleep(wait)
        self.s.settimeout(1); out = b""
        try:
            while True:
                d = self.s.recv(65536)
                if not d: break
                out += d
                if len(d) < 65536: break
        except Exception:
            pass
        return out.decode(errors="replace")

    def mem(self, addr, n):
        r = self.cmd(f"read-memory {addr} {n}", 0.4)
        hexs = [l for l in r.splitlines() if l and not l.startswith("command")]
        txt = "".join(hexs).strip()
        return bytes.fromhex(txt[:n * 2])

    def load(self, p, wait=6):
        self.cmd("hard-reset-cpu", 0.5)
        time.sleep(1.5)
        self.cmd(f"smartload {p}", 0.5)
        time.sleep(wait)

    def keys(self, text, ms=200):
        """Type text; a literal \n in text means ENTER."""
        for part in text.split("\n"):
            if part:
                self.cmd(f"send-keys-string {ms} {part}", 0.3 + len(part) * ms / 500)
            if part is not text.split("\n")[-1]:
                self.cmd(f"send-keys-ascii {ms} 13", 0.6)
        time.sleep(0.5)

    def screen(self):
        d_file = int.from_bytes(self.mem(0x400C, 2), "little")
        raw = self.mem(d_file, 25 * 33 + 2)
        rows, cur = [], []
        for b in raw[1:]:
            if b == 0x76:
                rows.append("".join(cur)); cur = []
                if len(rows) >= 24: break
            else:
                cur.append(SCREEN.get(b & 0x3F, "#") if b < 128 else SCREEN.get(b & 0x3F, "#").lower())
        return rows

    def wait_for(self, text, timeout=30):
        t0 = time.time()
        while time.time() - t0 < timeout:
            scr = "\n".join(self.screen())
            if text in scr:
                return scr
            time.sleep(0.4)
        return None

    def close(self):
        try: self.proc.kill()
        except Exception: pass


if __name__ == "__main__":
    e = Emu()
    e.load(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 6)
    print("\n".join(r.rstrip() for r in e.screen()))
    e.close()
