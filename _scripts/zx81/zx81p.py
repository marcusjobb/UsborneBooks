#!/usr/bin/env python3
"""Turn a ZX81 BASIC listing (text) into a .p tape file, with a strict lint.

Usage: zx81p.py listing.bas out.p
The lint refuses what a real ZX81 cannot enter (':' separators, ELSE, DATA, MID$ ...).
"""
import math
import re
import sys

KEYWORDS = {
    "RND": 64, "INKEY$": 65, "PI": 66,
    "AT": 193, "TAB": 194, "CODE": 196, "VAL": 197, "LEN": 198, "SIN": 199,
    "COS": 200, "TAN": 201, "ASN": 202, "ACS": 203, "ATN": 204, "LN": 205,
    "EXP": 206, "INT": 207, "SQR": 208, "SGN": 209, "ABS": 210, "PEEK": 211,
    "USR": 212, "STR$": 213, "CHR$": 214, "NOT": 215, "OR": 217, "AND": 218,
    "THEN": 222, "TO": 223, "STEP": 224, "LPRINT": 225, "LLIST": 226,
    "STOP": 227, "SLOW": 228, "FAST": 229, "NEW": 230, "SCROLL": 231,
    "CONT": 232, "DIM": 233, "REM": 234, "FOR": 235, "GOTO": 236,
    "GOSUB": 237, "INPUT": 238, "LOAD": 239, "LIST": 240, "LET": 241,
    "PAUSE": 242, "NEXT": 243, "POKE": 244, "PRINT": 245, "PLOT": 246,
    "RUN": 247, "SAVE": 248, "RAND": 249, "IF": 250, "CLS": 251,
    "UNPLOT": 252, "CLEAR": 253, "RETURN": 254, "COPY": 255,
}
OPS2 = {"**": 216, "<=": 219, ">=": 220, "<>": 221}
CHARS = {" ": 0, '"': 11, "£": 12, "$": 13, ":": 14, "?": 15, "(": 16, ")": 17,
         ">": 18, "<": 19, "=": 20, "+": 21, "-": 22, "*": 23, "/": 24,
         ";": 25, ",": 26, ".": 27}
for i, d in enumerate("0123456789"):
    CHARS[d] = 28 + i
for i in range(26):
    CHARS[chr(65 + i)] = 38 + i
# Words that exist on other BASICs but not on a ZX81.
FOREIGN = {"ELSE", "DATA", "READ", "RESTORE", "MID$", "LEFT$", "RIGHT$", "SPC",
           "ON", "DEF", "FN", "WHILE", "WEND", "ENDIF", "END", "LOCATE", "COLOR",
           "SCREEN", "OPEN", "CLOSE", "SWAP", "ASC", "VAL$", "STRING$", "SPACE$",
           "INSTR", "INKEY", "RANDOMIZE", "REPEAT", "UNTIL", "TIMER", "KEY",
           "BEEP", "SOUND", "PRINT#", "GET", "CHR", "SET", "RESET", "CLEAR", "CALL"}


class LintError(Exception):
    pass


def float5(v):
    """ZX81 five-byte floating point."""
    if v == 0:
        return bytes(5)
    if v != int(v) or v < 0 or v >= 65536:
        m, e = math.frexp(v)
        mant = round(m * 2**32)
        if mant >= 2**32:
            mant //= 2
            e += 1
        mant &= 0x7FFFFFFF
        return bytes([e + 128]) + mant.to_bytes(4, "big")
    m, e = math.frexp(float(v))
    mant = round(m * 2**32) & 0x7FFFFFFF
    return bytes([e + 128]) + mant.to_bytes(4, "big")


def tokenise(lineno, text):
    out = bytearray()
    i = 0
    n = len(text)
    seen_rem = False
    while i < n:
        c = text[i]
        if seen_rem:
            if c.upper() not in CHARS and c != " ":
                raise LintError(f"{lineno}: tecknet {c!r} finns inte på ZX81")
            out.append(CHARS[c.upper()])
            i += 1
            continue
        if c == '"':
            out.append(11)
            i += 1
            while i < n and text[i] != '"':
                ch = text[i]
                if ch == "\\":  # \" gives a quote inside a string (token "")
                    out.append(192)
                    i += 2
                    continue
                if ch.upper() not in CHARS:
                    raise LintError(f"{lineno}: tecknet {ch!r} i strängen finns inte på ZX81")
                if ch != ch.upper() and ch.isalpha():
                    raise LintError(f"{lineno}: gemener finns inte på ZX81: {ch!r}")
                out.append(CHARS[ch])
                i += 1
            if i >= n:
                raise LintError(f"{lineno}: strängen är inte avslutad")
            out.append(11)
            i += 1
            continue
        if text[i:i + 2] in OPS2:
            out.append(OPS2[text[i:i + 2]])
            i += 2
            continue
        if c.isalpha():
            j = i
            while j < n and text[j].isalpha():
                j += 1
            if j < n and text[j] == "$":
                j += 1
            word = text[i:j]
            if word in KEYWORDS:
                out.append(KEYWORDS[word])
                if word == "REM":
                    seen_rem = True
                i = j
                continue
            if word.upper() in FOREIGN or word.rstrip("$").upper() in FOREIGN:
                raise LintError(f"{lineno}: '{word}' finns inte på ZX81")
            if word != word.upper():
                raise LintError(f"{lineno}: använd versaler: {word!r}")
            # variable: ZX81 numeric names may be long, string/array/FOR names are one letter
            j = i
            while j < n and (text[j].isalnum()):
                j += 1
            name = text[i:j]
            # a run that is a keyword followed by more letters/digits is a typo in the source
            for kw in KEYWORDS:
                if len(kw) > 1 and name.startswith(kw) and name != kw and kw.isalpha() and len(name) > len(kw) and name[len(kw)].isalpha() is False:
                    raise LintError(f"{lineno}: skriv blanksteg efter {kw}: {name!r}")
            if j < n and text[j] == "$":
                if len(name) != 1:
                    raise LintError(f"{lineno}: strängnamn är en bokstav: {name}$")
                j += 1
            for ch in text[i:j]:
                out.append(CHARS[ch])
            i = j
            continue
        if c.isdigit() or (c == "." and i + 1 < n and text[i + 1].isdigit()):
            m = re.match(r"(\d+\.?\d*|\.\d+)(E[+-]?\d+)?", text[i:])
            lit = m.group(0)
            for ch in lit:
                out.append(CHARS[ch] if ch in CHARS else CHARS["E"] if ch == "E" else 0)
            out.append(0x7E)
            out += float5(float(lit))
            i += len(lit)
            continue
        if c == ":":
            raise LintError(f"{lineno}: ZX81 har inga ':'-satser, en sats per rad")
        if c in CHARS:
            out.append(CHARS[c])
            i += 1
            continue
        raise LintError(f"{lineno}: tecknet {c!r} finns inte på ZX81")
    return bytes(out)


def build(listing):
    lines = {}
    for raw in listing.splitlines():
        raw = raw.rstrip()
        if not raw.strip():
            continue
        m = re.match(r"\s*(\d+)\s?(.*)$", raw)
        if not m:
            raise LintError(f"rad utan radnummer: {raw!r}")
        no = int(m.group(1))
        if not 1 <= no <= 9999:
            raise LintError(f"radnummer utanför 1-9999: {no}")
        body = m.group(2)
        if len(body) > 0 and len(raw) > 200:
            raise LintError(f"{no}: raden är orimligt lång")
        lines[no] = tokenise(no, body.strip())
    prog = bytearray()
    for no in sorted(lines):
        body = lines[no] + b"\x76"
        prog += no.to_bytes(2, "big") + len(body).to_bytes(2, "little") + body
    base = 0x4009
    prog_start = 0x407D
    d_file = prog_start + len(prog)
    vars_ = d_file + 25
    e_line = vars_ + 1
    header = bytearray(prog_start - base)

    def w16(addr, val):
        header[addr - base:addr - base + 2] = val.to_bytes(2, "little")

    header[0] = 0
    w16(0x400A, 0)
    w16(0x400C, d_file)
    w16(0x400E, d_file + 1)
    w16(0x4010, vars_)
    w16(0x4012, 0)
    w16(0x4014, e_line)
    w16(0x4016, e_line + 4)
    w16(0x4018, 0)
    w16(0x401A, e_line + 5)
    w16(0x401C, e_line + 5)
    header[0x4022 - base] = 2
    w16(0x4023, 0)
    w16(0x4025, 0xFFFF)
    header[0x4027 - base] = 0
    header[0x4028 - base] = 55
    w16(0x4029, prog_start if lines else 0)  # NXTLIN: auto-run
    w16(0x402B, 0)
    w16(0x4034, 0xFFFF)
    header[0x403B - base] = 0x40
    w16(0x4039, 0x1821)
    data = bytes(header) + bytes(prog) + b"\x76" * 25 + b"\x80" + b"\x76\x80\x76"
    return data


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    try:
        data = build(open(src, encoding="utf-8").read())
    except LintError as e:
        print("FEL:", e, file=sys.stderr)
        sys.exit(1)
    open(dst, "wb").write(data)
    print(f"{dst}: {len(data)} byte")
