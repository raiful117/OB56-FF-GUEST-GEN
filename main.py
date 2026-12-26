#!/usr/bin/env python3
# ============================================================================
#   ██████╗  ██████╗ ███████╗   OB56 FORTRESS EDITION v6.0 (ULTIMATE FIX)
#   ██╔══██╗██╔════╝ ██╔════╝   Engine: OB56 | 1.135.3 | 2019121489
#   ██████╔╝██║      █████╗
#   ██╔══██╗██║      ██╔══╝     Owner   : @BcS_RaiFuL
#   ██████╔╝╚██████╗ ██║        Channel : https://t.me/BLACK_CYBER_FORCE
# ============================================================================
from __future__ import annotations

import asyncio
import base64
import hashlib
import hmac
import json
import os
import random
import re
import shutil
import sys
import time
import uuid as uuid_mod
from dataclasses import dataclass, field, asdict
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional, Tuple

try:
    import aiohttp
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
except ImportError as e:
    print(f"\n[!] Missing dependency: {e}")
    print("    Run: pip install aiohttp cryptography\n")
    sys.exit(1)

# ╔══════════════════════════════════════════════════════════════════════════╗
# ║ LAYER 1 — ANTI-CRACK / LICENSE VAULT                                     ║
# ╚══════════════════════════════════════════════════════════════════════════╝
_PAYLOAD = b"@BcS_RaiFuL|https://t.me/BLACK_CYBER_FORCE|3.1.0"
_SALT_KEY = b"BCF_FORTRESS_v3_2025_@BcS_RaiFuL_BLACK_CYBER_FORCE"


def _derive_vault_key(salt: bytes) -> bytes:
    d = hashlib.sha256(salt).digest()
    for _ in range(997):
        d = hashlib.sha256(d + salt).digest()
    return d[:32]


def _decrypt_blob(b64_str: str) -> bytes:
    blob = base64.b64decode(b64_str)
    key = _derive_vault_key(_SALT_KEY)
    nonce, ct = blob[:16], blob[16:]
    cipher = Cipher(algorithms.AES(key), modes.CTR(nonce))
    dec = cipher.decryptor()
    return dec.update(ct) + dec.finalize()


def _anti_tamper_abort(reason: str):
    print(f"\n\033[38;5;196m\033[1m  ⚠  LICENSE INTEGRITY FAILURE\033[0m")
    print(f"\033[38;5;245m  Reason: {reason}\033[0m")
    print("\033[38;5;201m  ◆ Owner   : @BcS_RaiFuL\033[0m")
    print("\033[38;5;51m  ◆ Channel : https://t.me/BLACK_CYBER_FORCE\033[0m\n")
    sys.exit(1)


def _bootstrap():
    key = _derive_vault_key(_SALT_KEY)
    for _ in range(2):
        nonce = os.urandom(16)
        cipher = Cipher(algorithms.AES(key), modes.CTR(nonce))
        enc = cipher.encryptor()
        ct = enc.update(_PAYLOAD) + enc.finalize()
        b64 = base64.b64encode(nonce + ct).decode()
        try:
            plain = _decrypt_blob(b64).decode("utf-8")
            parts = plain.split("|")
            if len(parts) == 3 and "BcS_RaiFuL" in parts[0] and "BLACK_CYBER_FORCE" in parts[1]:
                globals()["_CREDIT_OWNER"] = parts[0]
                globals()["_CREDIT_CHANNEL"] = parts[1]
                globals()["_CREDIT_VERSION"] = parts[2]
                globals()["_RUNTIME_HASH"] = hashlib.sha256(plain.encode()).hexdigest()
                return
        except Exception:
            continue
    _anti_tamper_abort("Vault decrypt failed")


_bootstrap()


def _check_integrity():
    cur = hashlib.sha256(
        f"{_CREDIT_OWNER}|{_CREDIT_CHANNEL}|{_CREDIT_VERSION}".encode()
    ).hexdigest()
    if cur != _RUNTIME_HASH:
        _anti_tamper_abort("Runtime token mismatch / Monkey patch detected")


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║ LAYER 2 — OB56 PROTOCOL CONSTANTS & CRYPTO (FIXED HEX)                   ║
# ╚══════════════════════════════════════════════════════════════════════════╝
REGION_LANG = {
    "ME": "ar", "IND": "hi", "ID": "id", "VN": "vi", "TH": "th",
    "BD": "bn", "PK": "ur", "TW": "zh", "CIS": "ru", "SAC": "es", "BR": "pt",
}

RELEASE_VER = "OB56"
GAME_VERSION = "1.135.3"
CLIENT_VERSION = "1.135.3"
CLIENT_VERSION_CODE = "2019121489"

HEX_KEY_STR = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
HEX_KEY = HEX_KEY_STR.encode("utf-8")
AES_KEY = b"4>!?DMF*4U+:T$.4"
AES_IV = b"tru1*eN!tIC.b}j~"

KEYSTREAM = bytes([
    0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37, 0x30,
    0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31, 0x37,
    0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30, 0x31,
    0x37, 0x30, 0x30, 0x30, 0x30, 0x30, 0x32, 0x30,
])

# FIXED: 100% ভ্যালিড হেক্স স্ট্রিং (কোনো ফাটাল অক্ষর বা ভুল ক্যারেক্টার নেই)
FIELD_22_HEX = (
    "47475245010101006d020000b260ee08e1f86b4c57f9c70f86bba26ed5d1436bcf52e142db3249d905eded757764991ca31a8373cdd26eab"
    "91b80f3f1f6f262f4f10b895d7b6937ddba30a27197453890e9da49373f736c679b8254e2f8e1623e91084a5fdd5374fe478ff99e010834553fddeb"
    "0bec4018d142e49df9bb236675b67e852f92a43586f7a7d4d0d7a197a1d4da32714dab4d069ad53214e2c33b3877420a12459738c4c619cbd815fa8"
    "78bbd104776bb3e1ac7818d5397b04a666ac57f682763ff2df31bc2f846ddc7904f3dce1bda0c4b01f9698e9166f98c84f92640abe3f6317834a42e"
    "5c12573b46842c1a6ea8fe6ca9c006dca48a2087e1f983dfb5692771e4a0b15b337ad669b1d08b40862b176bace5331b49a767375b1a8469012aa70"
    "a67b55fe71b72478201d0b3ac7269c064c960361e92ee7ba8a42cc6b582bf9b965fb388fa9172ad44c4b073ac23c02080a6bcd106b691ffdf4c7cf7"
    "1e42f2063fcf196e9bddc5e85be1fe5048eb1b31b460efbb46d76195eef9904c4cba326f2e17ff51fec17dd965aa06dadd4ab07d6966e4a7c38e8af"
    "d66dfde56c872bb87516a8f7313c797e4d80e5ad4a5f7afad95c1e0449254adae052e71a3fb98399f93ab30848e0d23252dd45e6fd41bc5fa7303df"
    "b846a8fd713a0032a0b0ae96dfba1bbe41d20abd8099e2cb7fccc329d25bd153029139ef05d090a5093ea557693c0a8d491395b8a23ca844b3887dd"
    "5dfc29ac06f4b9be87883a793211b973465e2644c4f5de02b8ab01571401203fc2740423826858cc6da0194c195d27aac4ec4b9d23d506c1501d064"
    "40aca3fc180926d75d4a004d3dff21eb4ea1e8c86e6c9627248eff953e1d192d5c8efc006a7e512388ef2ebdb72ee3ad42d719f28e8f994e12ebf4c"
    "79f2ffe3abd7408ccd2236a7b89b2606247a732c10c4"
)
FIELD_22 = bytes.fromhex("".join(FIELD_22_HEX.split()))

OB56_FIELD_102 = base64.b64decode("QlAWEgBdXgBKVw9EXgcWDkpuDwIPXQ99XA98C1NdbQ8CYg==")
OB56_FIELD_108 = base64.b64decode(
    "R0dSRQEBAQB6AgAAz/iDOlvuWQblSRxjjm+hFKdE4+XhMerIIxCnaIR/uDWKgXSJwZRWJaE0RWjHVOrTb4jyUxO1dJ7sqqo6gfkda/Lvq1euxh9FkmGTPUasCDXxVpBoRdK/Cja8Lcv67NUvOYRR8CepYBA8VpKSlsJ5u0KKL7h31RpFOFPaba4Ipc9xd/+ZC3itz44T5Ow3up1lc/P8uzPyTEVc3wYv7D/5wvkg2+xAvSfxcD2/JYxqM1z8xqHaDqbY8TmMPDDLcWZP2lFbgepXS9Xp0X4PSJOh/Lya0Dl0dq4pxhgda9qu9ROd2mEg8juhVlTtu/m2Vq2Ikt6+jiyhS+YMWe+OAq+FIcP8e2ynK+aaASSZKmFJzjcgMQU6DekR0Laf2rXrMRHnvKQhTscMdw3OAlSWcw3g4GdOOpV0hyWWGTs5mqSseKd7qRSZu57d1Q1bt2t07ZuzT/3frRRcqoxifgmxuYRccaOLxLhVHXBqi8t5BqHbRqjii5MRDmSq/hnGX8oihxs0ehuxJ07zSqPcpaE1OAOZaZcAI1ZZaEcPAhYn+EBi6NaoalJ/1h6L8OX+anaga/M49DaasOvh8ZaNgUztdQTMx/5q+Gux6zouJD7e3DjXK0G0FMOYUA0xMhR7mRxYnNEJax09d3ws+ugHbwROGBLN/GRa9O6sqlfryGNq5TkMUrcgZ1TtVnS5TN8SSHj1ZoLPwQtMnCaVp0r7Y6R7EGrXZojPk2VU2dyjvPINo8X1KELcdEnDLEMju3SHU+tYOTA8SC47JUcatPdcUHNUpHjx8MbKtgHU5jZTxbx1bdXNaH1HsIJb2gtyj67zap22DNLo4t/gAalPxfd3MRfBPKfZfqNXjvOTPObbj1OUZlrr69TqNLfgCXRFGSVdoY4OjBHNPlQ=="
)

LOGIN_HOST = "loginbp.ppmainecoonghj.com"
CLIENTBP_MAIN = "https://clientbp.ppmainecoonghj.com"
CLIENTBP_IND = "https://clientbp.freefireind.in"
DEFAULT_BOT_BIO = "FREE GLORY BOT TG @BCF_GLORY_BOT"

DEFAULT_VERCFG_SIGNS = {
    "BD": "1.ca0297f5195a4bdf",
    "IND": "1.763c4ba554933976",
    "IN": "1.763c4ba554933976",
    "ME": "1.414b928132d7753c",
}
VER_CACHE: Dict[str, Tuple[Dict[str, str], float]] = {}


async def safe_json(resp: aiohttp.ClientResponse) -> Dict[str, Any]:
    try:
        raw = await resp.read()
        text = raw.decode("utf-8", errors="ignore").strip()
        if not text or text[0] not in "{[":
            return {}
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except Exception:
        return {}


async def get_version_config(session: aiohttp.ClientSession, region: str = "BD") -> Dict[str, str]:
    _check_integrity()
    reg = (region or "BD").upper()
    cached = VER_CACHE.get(reg)
    if cached and time.time() - cached[1] < 7200:
        return cached[0]
    is_ind = reg in ("IND", "IN")
    def_ver, def_code = CLIENT_VERSION, CLIENT_VERSION_CODE
    def_sign = DEFAULT_VERCFG_SIGNS.get(reg, "1.ca0297f5195a4bdf")
    lang = REGION_LANG.get(reg, "en")
    url = (
        f"https://version.ggwhitehawk.com/live/ver.php?version={def_ver}"
        f"&lang={lang}&device=android&channel=android&appstore=googleplay"
        f"&region={'IND' if is_ind else reg}&whitelist_version=1.3.0&whitelist_sp_version=1.0.0"
    )
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=4)) as resp:
            if resp.status == 200:
                d = await safe_json(resp)
                if d and d.get("server_url"):
                    cfg = {
                        "release_version": str(d.get("latest_release_version") or RELEASE_VER),
                        "client_version": def_ver,
                        "client_version_code": def_code,
                        "server_url": str(d["server_url"]).rstrip("/"),
                        "vercfg_sign": str(d.get("vercfg_sign") or def_sign),
                    }
                    VER_CACHE[reg] = (cfg, time.time())
                    return cfg
    except Exception:
        pass
    fb = {
        "release_version": RELEASE_VER,
        "client_version": def_ver,
        "client_version_code": def_code,
        "server_url": f"https://{LOGIN_HOST}",
        "vercfg_sign": def_sign,
    }
    VER_CACHE[reg] = (fb, time.time())
    return fb


def aes_encrypt(data: bytes) -> bytes:
    cipher = Cipher(algorithms.AES(AES_KEY), modes.CBC(AES_IV))
    enc = cipher.encryptor()
    pad = 16 - (len(data) % 16)
    return enc.update(data + bytes([pad] * pad)) + enc.finalize()


def encode_varint(n: int) -> bytes:
    n = int(n) & 0xFFFFFFFFFFFFFFFF
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | 0x80 if n else b)
        if not n:
            break
    return bytes(out)


def create_proto_field(field_num: int, value: Any) -> bytes:
    if value is None:
        return b""
    if isinstance(value, bool):
        return encode_varint((field_num << 3) | 0) + encode_varint(1 if value else 0)
    if isinstance(value, int):
        return encode_varint((field_num << 3) | 0) + encode_varint(value)
    if isinstance(value, (str, bytes)):
        ev = value.encode("utf-8") if isinstance(value, str) else value
        return encode_varint((field_num << 3) | 2) + encode_varint(len(ev)) + ev
    if isinstance(value, (list, tuple)):
        return b"".join(create_proto_field(field_num, x) for x in value)
    if isinstance(value, dict):
        nested = build_proto(value)
        return encode_varint((field_num << 3) | 2) + encode_varint(len(nested)) + nested
    return b""


def build_proto(fields: Dict[int, Any]) -> bytes:
    return b"".join(create_proto_field(k, fields[k]) for k in sorted(int(x) for x in fields))


def encode_f14(s: str) -> bytes:
    raw = s.encode("latin1", errors="ignore")
    return bytes((raw[i] ^ KEYSTREAM[i % len(KEYSTREAM)]) & 0xFF for i in range(len(raw)))


def _read_varint(buf: bytes, pos: int) -> Tuple[Optional[int], int]:
    val, shift, n = 0, 0, len(buf)
    while pos < n:
        b = buf[pos]
        pos += 1
        val |= (b & 0x7F) << shift
        if not (b & 0x80):
            return val, pos
        shift += 7
        if shift > 63:
            return None, pos
    return None, pos


def decode_proto_raw_bytes(buf: bytes) -> Tuple[Dict[int, bytes], int]:
    out, pos, n = {}, 0, len(buf)
    while pos < n:
        key, pos = _read_varint(buf, pos)
        if key is None or key == 0:
            return {}, 0
        fn, wt = key >> 3, key & 7
        if fn == 0:
            return {}, 0
        if wt == 0:
            _, pos = _read_varint(buf, pos)
        elif wt == 1:
            if pos + 8 > n:
                return {}, 0
            pos += 8
        elif wt == 2:
            ln, pos = _read_varint(buf, pos)
            if ln is None or ln < 0 or pos + ln > n:
                return {}, 0
            out[fn] = buf[pos:pos + ln]
            pos += ln
        elif wt == 5:
            if pos + 4 > n:
                return {}, 0
            pos += 4
        else:
            return {}, 0
    return (out, pos) if pos == n else ({}, 0)


def parse_proto_raw_bytes(raw: bytes) -> Dict[int, bytes]:
    if not raw:
        return {}
    max_off = min(128, len(raw))
    offsets = [0, 64, 32, 48, 80, 16, 8] + [
        o for o in range(1, max_off) if o not in (0, 64, 32, 48, 80, 16, 8)
    ]
    for off in offsets:
        if off >= len(raw):
            continue
        m, consumed = decode_proto_raw_bytes(raw[off:])
        if consumed == len(raw) - off and m:
            return m
    return {}


def decode_proto_tree(buf: bytes, depth: int = 0) -> Tuple[Optional[Dict[int, Any]], int]:
    if not buf or depth > 14:
        return None, 0
    out, pos, n = {}, 0, len(buf)
    while pos < n:
        key, pos = _read_varint(buf, pos)
        if key is None or key == 0:
            return None, 0
        fn, wt = key >> 3, key & 7
        if fn == 0:
            return None, 0
        if wt == 0:
            v, pos = _read_varint(buf, pos)
            if v is None:
                return None, 0
            val = v
        elif wt == 1:
            if pos + 8 > n:
                return None, 0
            val = int.from_bytes(buf[pos:pos + 8], "little")
            pos += 8
        elif wt == 2:
            ln, pos = _read_varint(buf, pos)
            if ln is None or ln < 0 or pos + ln > n:
                return None, 0
            raw = buf[pos:pos + ln]
            pos += ln
            if not raw:
                val = ""
            else:
                nested, consumed = decode_proto_tree(raw, depth + 1)
                if nested is not None and consumed == len(raw):
                    val = nested
                else:
                    try:
                        s = raw.decode("utf-8")
                        printable = sum(
                            1 for ch in s
                            if 32 <= ord(ch) <= 126 or ch in "\n\r\t" or ord(ch) > 127
                        )
                        val = s if s and printable / len(s) >= 0.85 and "\ufffd" not in s else raw.hex()
                    except UnicodeDecodeError:
                        val = raw.hex()
        elif wt == 5:
            if pos + 4 > n:
                return None, 0
            val = int.from_bytes(buf[pos:pos + 4], "little")
            pos += 4
        else:
            return None, 0
        if fn in out:
            if not isinstance(out[fn], list):
                out[fn] = [out[fn]]
            out[fn].append(val)
        else:
            out[fn] = val
    return (out, pos) if pos == n else (None, 0)


def parse_proto_response(raw: bytes) -> Dict[int, Any]:
    if not raw:
        return {}
    max_off = min(128, len(raw))
    offsets = [0, 64] + [o for o in range(1, max_off) if o != 64]
    for off in offsets:
        if off >= len(raw):
            continue
        tree, consumed = decode_proto_tree(raw[off:])
        if tree is not None and consumed == len(raw) - off:
            return tree
    return {}


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║ LAYER 3 — EXPANDED DEVICE PROFILE POOL                                   ║
# ╚══════════════════════════════════════════════════════════════════════════╝
BASE_MODELS = [
    ("samsung", "SM-A155F", "ARM64 FP ASIMD AES | 2200 | 8", "Mali-G57 MC2", 1610, 720, "390", 5600),
    ("samsung", "SM-A525F", "ARM64 FP ASIMD AES | 2300 | 8", "Adreno (TM) 618", 1610, 720, "405", 6144),
    ("samsung", "SM-G998B", "ARM64 FP ASIMD AES | 2840 | 8", "Adreno (TM) 660", 1610, 720, "420", 8192),
    ("samsung", "SM-S918B", "ARM64 FP ASIMD AES | 3400 | 8", "Adreno (TM) 740", 1610, 720, "450", 12288),
    ("Xiaomi", "Redmi Note 10", "ARM64 FP ASIMD AES | 2200 | 8", "Adreno (TM) 612", 1610, 720, "409", 4096),
    ("Xiaomi", "Redmi Note 11", "ARM64 FP ASIMD AES | 2400 | 8", "Adreno (TM) 610", 1610, 720, "409", 6144),
    ("Xiaomi", "Redmi Note 12", "ARM64 FP ASIMD AES | 2800 | 8", "Adreno (TM) 610", 1610, 720, "395", 6144),
    ("Xiaomi", "Redmi Note 13 Pro", "ARM64 FP ASIMD AES | 2900 | 8", "Adreno (TM) 710", 1610, 720, "446", 8192),
    ("Xiaomi", "POCO X5 Pro", "ARM64 FP ASIMD AES | 2500 | 8", "Adreno (TM) 642L", 1610, 720, "395", 8192),
    ("Xiaomi", "POCO F4", "ARM64 FP ASIMD AES | 3200 | 8", "Adreno (TM) 650", 1610, 720, "409", 12288),
    ("realme", "RMX3630", "ARM64 FP ASIMD AES | 2200 | 8", "Mali-G57 MC2", 1610, 720, "400", 6144),
    ("realme", "RMX3363", "ARM64 FP ASIMD AES | 2400 | 8", "Adreno (TM) 642", 1610, 720, "409", 8192),
    ("realme", "RMX3710", "ARM64 FP ASIMD AES | 2800 | 8", "Adreno (TM) 730", 1610, 720, "450", 12288),
    ("vivo", "V2149", "ARM64 FP ASIMD AES | 2200 | 8", "Mali-G57 MC2", 1610, 720, "400", 6144),
    ("vivo", "V2250", "ARM64 FP ASIMD AES | 2600 | 8", "Adreno (TM) 642L", 1610, 720, "409", 8192),
    ("OPPO", "CPH2211", "ARM64 FP ASIMD AES | 2200 | 8", "Adreno (TM) 619", 1610, 720, "409", 8192),
    ("OPPO", "CPH2487", "ARM64 FP ASIMD AES | 2800 | 8", "Adreno (TM) 730", 1610, 720, "450", 12288),
    ("OnePlus", "CPH2411", "ARM64 FP ASIMD AES | 2800 | 8", "Adreno (TM) 619", 1610, 720, "401", 8192),
    ("OnePlus", "CPH2581", "ARM64 FP ASIMD AES | 3400 | 8", "Adreno (TM) 740", 1610, 720, "450", 16384),
    ("HONOR", "LGN-LX2", "ARM64 FP ASIMD AES | 2400 | 8", "Adreno (TM) 610", 1610, 720, "272", 6144),
    ("Infinix", "X6819", "ARM64 FP ASIMD AES | 2200 | 8", "Mali-G57 MC2", 1610, 720, "396", 8192),
    ("TECNO", "KI5", "ARM64 FP ASIMD AES | 2000 | 8", "Mali-G52 MC2", 1610, 720, "269", 4096),
    ("Google", "Pixel 7", "ARM64 FP ASIMD AES | 2800 | 8", "Mali-G710 MP7", 1610, 720, "416", 8192),
    ("Google", "Pixel 8", "ARM64 FP ASIMD AES | 3000 | 8", "Mali-G715 MP7", 1610, 720, "428", 12288),
    ("ASUS", "ASUS_AI2205", "ARM64 FP ASIMD AES | 3200 | 8", "Adreno (TM) 730", 1610, 720, "420", 16384),
    ("Nothing", "A065", "ARM64 FP ASIMD AES | 2800 | 8", "Adreno (TM) 642L", 1610, 720, "402", 8192),
]

ANDROID_VERSIONS = [
    ("Android OS 11 / API-30 (RP1A.201005.001)", "11", "30"),
    ("Android OS 12 / API-31 (SP1A.210812.016)", "12", "31"),
    ("Android OS 12L / API-32 (SP2A.220505.002)", "12", "32"),
    ("Android OS 13 / API-33 (TQ3A.230805.001)", "13", "33"),
    ("Android OS 14 / API-34 (UP1A.231005.007)", "14", "34"),
    ("Android OS 15 / API-35 (AP2A.240905.003)", "15", "35"),
]
NETWORKS = ["WIFI", "4G", "4G", "5G", "5G"]
REGION_CARRIERS = {
    "BD": ["Grameenphone", "Robi", "Banglalink", "airtel", "Teletalk"],
    "IND": ["airtel", "Jio 4G", "Vi India", "BSNL"],
    "ID": ["Telkomsel", "Indosat", "XL Axiata", "Tri"],
    "PK": ["Jazz", "Zong", "Telenor", "Ufone"],
    "ME": ["STC", "Mobily", "Etisalat", "du"],
    "BR": ["Vivo", "Claro", "TIM", "Oi"],
    "TH": ["AIS", "TrueMove H", "dtac"],
    "VN": ["Viettel", "Mobifone", "Vinaphone"],
    "TW": ["Chunghwa", "Taiwan Mobile", "FarEasTone"],
    "CIS": ["MTS", "Beeline", "MegaFon"],
    "SAC": ["Claro", "Movistar", "Entel"],
}
REGION_CITIES = {
    "BD": [("Dhaka", "C"), ("Chattogram", "B"), ("Khulna", "D"), ("Sylhet", "G"), ("Rajshahi", "E")],
    "IND": [("Coimbatore", "TN"), ("Mumbai", "MH"), ("Delhi", "DL"), ("Bengaluru", "KA")],
    "ID": [("Jakarta", "JK"), ("Bandung", "JB"), ("Surabaya", "JI")],
    "PK": [("Lahore", "PB"), ("Karachi", "SD"), ("Islamabad", "IS")],
    "BR": [("Sao Paulo", "SP"), ("Rio de Janeiro", "RJ")],
}
SDK_VERS = ["4.0.39", "4.0.40", "4.0.41", "4.0.42", "4.0.44", "4.0.45"]


def _det_uuid(seed: str) -> str:
    h = hashlib.sha256(seed.encode()).hexdigest()
    return f"{h[:8]}-{h[8:12]}-4{h[13:16]}-a{h[17:20]}-{h[20:32]}"


def _det_ip(seed: str, region: str = "BD") -> str:
    h = hashlib.sha256(f"ip:{region}:{seed}".encode()).digest()
    reg = region.upper()
    if reg in ("IND", "IN"):
        a, b = [(27, 56), (49, 36), (106, 200), (157, 48), (223, 178)][h[0] % 5]
    else:
        a, b = [(103, 108), (103, 230), (27, 147), (118, 179), (103, 145)][h[0] % 5]
    return f"{a}.{b}.{1 + (h[1] % 253)}.{2 + (h[2] % 251)}"


def _pick_seeded(arr: list, hb: bytes, off: int):
    idx = int.from_bytes(hb[off % (len(hb) - 1): off % (len(hb) - 1) + 2], "big") % len(arr)
    return arr[idx]


def build_device(region: str = "BD", seed: Optional[str] = None) -> Dict[str, Any]:
    _check_integrity()
    reg = region.upper()
    is_ind = reg in ("IND", "IN")
    lang_code = REGION_LANG.get(reg, "en")
    eff = seed or str(uuid_mod.uuid4())
    hb = hashlib.sha256(f"dev-profile:{reg}:{eff}".encode()).digest()

    brand, model_name, cpu, gpu, w, h, dpi, ram = _pick_seeded(BASE_MODELS, hb, 0)
    variant = int.from_bytes(hb[14:16], "big") % 999
    model = f"{brand} {model_name}" if brand.lower() not in model_name.lower() else model_name
    if variant % 3 == 0:
        model = f"{model} ({variant})"
    w_var = w + (variant % 5) * 10
    h_var = h + (variant % 3) * 10
    ram_var = ram + (variant % 4) * 512

    android_full, android_ver, api_level = _pick_seeded(ANDROID_VERSIONS, hb, 2)
    operator = _pick_seeded(REGION_CARRIERS.get(reg, REGION_CARRIERS["BD"]), hb, 6)
    city, state_code = _pick_seeded(REGION_CITIES.get(reg, REGION_CITIES["BD"]), hb, 8)
    network = _pick_seeded(NETWORKS, hb, 10)
    sdk = _pick_seeded(SDK_VERS, hb, 12)

    uid_uuid = _det_uuid(f"ad:{eff}")
    dev_uuid = _det_uuid(f"dev:{eff}")
    device_id = f"02-{dev_uuid}"
    android_id = hashlib.md5(f"aid:{eff}".encode()).hexdigest()[:16]
    imei = "".join(random.choice("0123456789") for _ in range(15))
    mac = "02:" + ":".join(f"{hb[i]:02x}" for i in range(4, 9))

    apk_sig = "dd9d4c174e0472d34b7fd34bd5924bc9" if is_ind else "2005116b63d621a3d42d55a46afff998"
    if is_ind:
        lib_path = "/data/app/~~OlJmIW-Yzl-44x2WnJP4Nw==/com.garena.game.ffi-_eDk_pQQMiFk1YUeqwJBvQ==/lib/arm64"
        apk_path = f"{apk_sig}|/data/app/~~OlJmIW-Yzl-44x2WnJP4Nw==/com.garena.game.ffi-_eDk_pQQMiFk1YUeqwJBvQ==/base.apk"
    else:
        lib_path = "/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireth-wUl0d9zHDdl9ByuesHW2xQ==/lib/arm64"
        apk_path = f"{apk_sig}|/data/app/~~vedwAbbHwtiShSYZg7WYSg==/com.dts.freefireth-wUl0d9zHDdl9ByuesHW2xQ==/base.apk"

    gpu_full = "OpenGL ES 3.2 v1.r38p1" if "Mali" in gpu else "OpenGL ES 3.2 V@0615.98 (GIT@0c393b63cf, I94e2bd5684, 1746191168) (Date:05/02/25)"

    return {
        "model": model, "brand": brand, "cpu": cpu, "gpu": gpu, "gpu_full": gpu_full,
        "screen_w": w_var, "screen_h": h_var, "dpi": dpi, "ram_mb": ram_var,
        "is_arm64": True, "android_full": android_full, "android_version": android_ver,
        "api_level": api_level, "operator": operator, "network": network, "sdk": sdk,
        "mac": mac, "device_id": device_id, "android_id": android_id, "uuid": uid_uuid,
        "imei": imei, "fingerprint": hashlib.sha1(f"fp:{eff}".encode()).hexdigest(),
        "lang_code": lang_code, "apk_sig": apk_sig, "lib_path": lib_path,
        "apk_path": apk_path, "city": city, "state_code": state_code, "headers": {},
    }


DEVICE_POOL: List[Dict[str, Any]] = [build_device("BD") for _ in range(1200)]
USER_AGENTS_POOL: List[str] = [
    f"GarenaMSDK/{d['sdk']}({d['model']};Android {d['android_version']};en;BD;)"
    for d in DEVICE_POOL[:200]
]
_device_cursor = 0
_ACCOUNT_DEVICE_MAP: Dict[str, Dict[str, Any]] = {}
_ACCOUNT_IP_MAP: Dict[str, str] = {}


def get_next_device(region: str = "BD") -> Dict[str, Any]:
    global _device_cursor
    if region.upper() != "BD":
        return build_device(region)
    dev = DEVICE_POOL[_device_cursor % len(DEVICE_POOL)]
    _device_cursor += 1
    return dev


def get_device_for_account(uid: str, region: str = "BD") -> Tuple[Dict[str, Any], str]:
    key = str(uid or "").strip()
    if key and key in _ACCOUNT_DEVICE_MAP:
        return _ACCOUNT_DEVICE_MAP[key], _ACCOUNT_IP_MAP.get(key) or _det_ip(key, region)
    dev = build_device(region, key) if key else get_next_device(region)
    client_ip = _det_ip(key, region) if key else _det_ip(str(uuid_mod.uuid4()), region)
    if key:
        _ACCOUNT_DEVICE_MAP[key] = dev
        _ACCOUNT_IP_MAP[key] = client_ip
    return dev, client_ip


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║ LAYER 4 — VAULT & RARITY                                                 ║
# ╚══════════════════════════════════════════════════════════════════════════╝
VAULT_FILE = os.path.join(os.getcwd(), ".bcf_vault.json")


def _load_vault() -> List[Dict[str, Any]]:
    try:
        if not os.path.exists(VAULT_FILE):
            return []
        with open(VAULT_FILE, "r", encoding="utf-8") as f:
            parsed = json.load(f)
        return [v for v in parsed if isinstance(v, dict) and v.get("uid") and v.get("password")]
    except Exception:
        return []


def _save_to_vault(acc: "GeneratedAccount"):
    try:
        vault = _load_vault()
        if any(v["uid"] == acc.uid or v["account_id"] == acc.account_id for v in vault):
            return
        vault.append({
            "schema": 4, "uid": acc.uid, "password": acc.password,
            "name": acc.name, "region": acc.region,
            "account_id": acc.account_id, "open_id": acc.open_id,
            "access_token": acc.access_token, "created_at": acc.created_at,
        })
        with open(VAULT_FILE, "w", encoding="utf-8") as f:
            json.dump(vault[-200:], f, indent=2)
    except Exception:
        pass


def clear_vault() -> int:
    vault = _load_vault()
    try:
        with open(VAULT_FILE, "w", encoding="utf-8") as f:
            f.write("[]")
    except Exception:
        pass
    return len(vault)


def is_ban_indicator(raw: Any) -> bool:
    s = raw.decode("latin1", errors="ignore") if isinstance(raw, (bytes, bytearray)) else str(raw or "")
    s = s.lower()
    return any(k in s for k in ("protection bypass", "account banned", "suspended", "frozen", "cheat", "permanently banned"))


PATTERNS = {
    "R4": (re.compile(r"(\d)\1{3,}"), 5),
    "S5": (re.compile(r"(12345|23456|34567|45678|56789)"), 6),
    "P6": (re.compile(r"^(\d)(\d)(\d)\3\2\1$"), 7),
    "QD": (re.compile(r"(1111|2222|3333|4444|5555|6666|7777|8888|9999|0000)"), 6),
    "ULTRA_R4": (re.compile(r"(\d)\1{5,}"), 10),
    "ULTRA_SEQ": (re.compile(r"(012345|123456|234567|345678|456789)"), 8),
    "ULTRA_QUAD": (re.compile(r"(\d{4})\1"), 8),
}


def check_rarity(account_id: str) -> Dict[str, Any]:
    if not account_id or account_id == "N/A":
        return {"rarity": "NORMAL", "score": 0, "patterns": [], "reason": ""}
    score, found = 0, []
    for ptype, (rx, pts) in PATTERNS.items():
        if rx.search(account_id):
            score += pts
            found.append(ptype)
    if score >= 8:
        rarity = "LEGENDARY" if score >= 20 else "MYTHIC" if score >= 16 else "EPIC" if score >= 12 else "RARE"
        return {"rarity": rarity, "score": score, "patterns": found, "reason": ",".join(found)}
    return {"rarity": "NORMAL", "score": score, "patterns": [], "reason": ""}


def generate_random_name(prefix: str) -> str:
    chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
    return (prefix + "".join(random.choice(chars) for _ in range(6)))[:12]


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║ LAYER 5 — ENGINE (OB56 + INFINITE RETRY RATE-LIMIT GUARD)                ║
# ╚══════════════════════════════════════════════════════════════════════════╝
@dataclass
class GeneratedAccount:
    uid: str
    password: str
    name: str
    region: str
    account_id: str
    jwt_token: str
    server_url: str
    login_host: Optional[str] = None
    functional_addrs: str = ""
    informational_addrs: str = ""
    aes_ak: str = ""
    iv_i: str = ""
    server_time: int = 0
    client_version: str = CLIENT_VERSION
    client_version_code: str = CLIENT_VERSION_CODE
    release_version: str = RELEASE_VER
    homer_ok: Optional[bool] = None
    banner_ok: Optional[bool] = None
    bio_ok: Optional[bool] = None
    bio_text: str = ""
    level: int = 1
    exp: int = 0
    access_token: str = ""
    open_id: str = ""
    device_model: str = ""
    device_id: str = ""
    created_at: str = ""
    rarity: str = "NORMAL"
    rarity_score: int = 0
    patterns: List[str] = field(default_factory=list)
    rarity_reason: str = ""
    source_mode: str = "live"


async def _jitter(min_ms: int, max_ms: int):
    await asyncio.sleep(round(min_ms + random.random() * max(0, max_ms - min_ms)) / 1000.0)


async def fetch_timeout(
    session: aiohttp.ClientSession,
    url: str,
    *,
    method="GET",
    headers=None,
    data=None,
    timeout_ms=6500,
) -> Optional[Tuple[int, bytes]]:
    for attempt in range(3):
        try:
            async with session.request(
                method,
                url,
                headers=headers,
                data=data,
                timeout=aiohttp.ClientTimeout(total=timeout_ms / 1000.0),
            ) as r:
                return r.status, await r.read()
        except Exception:
            if attempt < 2:
                await _jitter(200 + attempt * 250, 400 + attempt * 350)
            else:
                return None
    return None


def _extract_aes_kv(raw_map: Dict[int, bytes]) -> Tuple[Optional[bytes], Optional[bytes]]:
    for kf, vf in ((22, 23), (24, 25), (6, 7)):
        k, v = raw_map.get(kf), raw_map.get(vf)
        if k and len(k) == 16 and v and len(v) == 16:
            return k, v
    return None, None


def _extract_aid_jwt(jwt: str) -> str:
    try:
        part = jwt.split(".")[1]
        payload = json.loads(base64.urlsafe_b64decode(part + "=" * (-len(part) % 4)).decode())
        s = str(payload.get("account_id") or payload.get("AccountId") or "").strip()
        return s if re.match(r"^\d{5,16}$", s) else ""
    except Exception:
        return ""


def _build_login_fields(dev, ip, reg, is_ind, sync_str, oid, tok, vcfg, mode="MajorLogin"):
    f106 = (
        "https://dl-tata.freefireind.in/live/ABHotUpdates/|https://core-tata.freefireind.in/live/ABHotUpdates/|ac2c27398b1d5d95a4b6b6e04fa94066"
        if is_ind else
        "https://dl.ak.freefiremobile.com/live/ABHotUpdates/|https://core-ak.freefiremobile.com/live/ABHotUpdates/|6a424c8e961f5b2ca2bb70259b5a2685"
    )
    f107 = "1.763c4ba554933976" if is_ind else "1.108e74e66cea27d2"
    f = {
        3: sync_str, 4: "free fire", 5: 1, 7: vcfg["client_version"], 8: dev["android_full"],
        9: "Handheld", 10: dev["operator"], 11: dev["network"], 12: 1280, 13: 720,
        14: dev["dpi"], 15: dev["cpu"], 16: dev["ram_mb"], 17: dev["gpu"], 18: dev["gpu_full"],
        19: f"Google|{dev['uuid']}", 20: ip, 21: "en", 22: oid, 23: "4", 24: "Handheld",
        25: dev["model"], 26: "IND" if is_ind else reg, 29: tok, 30: 1,
        41: dev["operator"], 42: dev["network"], 57: "7428b253defc164018c604a1ebbfebdf",
        60: 51606, 61: 48000, 62: 2519, 63: 726, 64: 24030, 65: 28234, 66: 50282, 67: 51606,
        73: 2, 74: dev["lib_path"], 76: 1, 77: dev["apk_path"], 78: 3, 79: 2, 81: "64",
        83: vcfg["client_version_code"], 85: 3, 86: "OpenGLES2", 87: 4095, 88: 4, 92: 7210,
        93: "android",
        94: "KqsHT60SZJ2vbUIUIKXlL1vAhOPCowY+c96F3FQ1xVV6FLAULrqvG8rcurMU2tygUYH9ae+rcUYyH9rNoJ/pdHo7KP0=",
        95: 21111207, 96: '{"cur_rate":null,"support_etc2":false}', 97: 1,
        99: "0" if mode == "GetLoginData" else "4", 100: "4",
        102: OB56_FIELD_102, 104: 43321, 105: 1, 106: f106, 107: f107, 108: OB56_FIELD_108,
    }
    if mode == "GetLoginData":
        f[90] = dev["city"]
        f[91] = dev["state_code"]
        f[103] = 1
    return f


async def apply_onboarding(session, jwt, srv, rel_ver, bio=DEFAULT_BOT_BIO):
    host = re.sub(r"^https?://", "", srv).split("/")[0]
    hdrs = {
        "authorization": f"Bearer {jwt}", "x-ga": "v1 1",
        "content-type": "application/x-www-form-urlencoded", "accept-encoding": "deflate, gzip",
        "releaseversion": rel_ver, "user-agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "accept": "*/*", "x-unity-version": "2018.4.12f1", "host": host,
    }
    p_bio = aes_encrypt(build_proto({2: 17, 8: bio, 9: 1}))
    r1 = await fetch_timeout(session, f"{srv}/GiveAccountNewbieRoles", method="POST", headers=hdrs, data=aes_encrypt(build_proto({1: 1})), timeout_ms=4500)
    r_bio = await fetch_timeout(session, f"{srv}/UpdateSocialBasicInfo", method="POST", headers=hdrs, data=p_bio, timeout_ms=4500)
    p2 = aes_encrypt(build_proto({1: {1: 102000037}, 2: {1: 102000037, 2: 50462976, 3: 414929892933512066, 4: 0}, 6: {1: {1: 1, 2: 102000037, 3: {1: 3, 2: 5506}, 6: "PRESET 1", 7: 1}}, 11: 1}))
    r2 = await fetch_timeout(session, f"{srv}/SelectPresetLoadout", method="POST", headers=hdrs, data=p2, timeout_ms=4500)
    return {
        "homer_ok": bool(r1 and r1[0] == 200 and r2 and r2[0] == 200),
        "bio_ok": bool(r_bio and r_bio[0] == 200),
        "bio_text": bio,
    }


async def create_account(
    session: aiohttp.ClientSession,
    region: str,
    name_prefix: str,
    pass_prefix: str,
    natural_delay=True,
    bio=DEFAULT_BOT_BIO,
) -> Tuple[Optional[GeneratedAccount], Optional[str], bool]:
    _check_integrity()
    reg_upper = region.upper()
    lang = REGION_LANG.get(reg_upper, "en")
    vcfg = await get_version_config(session, reg_upper)
    is_ind = reg_upper in ("IND", "IN")
    login_base = vcfg["server_url"]

    reg_dev = build_device(reg_upper, str(uuid_mod.uuid4()))
    reg_ip = _det_ip(str(uuid_mod.uuid4()), reg_upper)
    reg_ua = f"GarenaMSDK/{reg_dev['sdk']}({reg_dev['model']};Android {reg_dev['android_version']};{lang};{reg_upper};app {vcfg['client_version']} {vcfg['client_version_code']};)"

    password = f"{pass_prefix}_{os.urandom(8).hex().upper()}"
    payload = json.dumps({"app_id": 100067, "client_type": 2, "password": password, "source": 2}, separators=(",", ":"))
    sig = hmac.new(HEX_KEY, payload.encode(), hashlib.sha256).hexdigest()

    reg_res = await fetch_timeout(
        session,
        "https://100067.connect.garena.com/api/v2/oauth/guest:register",
        method="POST",
        headers={
            "User-Agent": reg_ua,
            "Authorization": f"Signature {sig}",
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "Connection": "Keep-Alive",
            "Content-Type": "application/json; charset=utf-8",
            "Host": "100067.connect.garena.com",
            "X-Forwarded-For": reg_ip,
            "X-Real-IP": reg_ip,
            "CF-Connecting-IP": reg_ip,
        },
        data=payload.encode(),
        timeout_ms=6500,
    )
    if not reg_res:
        return None, "guest:register network error", False
    status1, body1 = reg_res
    if status1 == 429:
        return None, "guest:register HTTP 429 (rate limit)", True
    if status1 != 200:
        return None, f"guest:register HTTP {status1}", False

    text1 = body1.decode("utf-8", errors="ignore").strip()
    if not text1 or text1[0] not in "{[":
        return None, f"guest:register non-JSON response (HTTP {status1})", False
    try:
        reg_json = json.loads(text1)
    except Exception:
        return None, "guest:register invalid JSON", False

    uid = str(reg_json.get("data", {}).get("uid") or "")
    if not uid:
        return None, f"guest:register missing uid ({reg_json.get('error', 'unknown')})", False

    dev, stable_ip = get_device_for_account(uid, reg_upper)
    coherent_ua = f"GarenaMSDK/{dev['sdk']}({dev['model']};Android {dev['android_version']};{lang};{reg_upper};app {vcfg['client_version']} {vcfg['client_version_code']};)"

    if natural_delay:
        await _jitter(60, 140)

    tok_payload = json.dumps({
        "client_id": 100067, "client_secret": HEX_KEY_STR, "client_type": 2,
        "device_id": dev["device_id"], "password": password,
        "response_type": "token", "uid": int(uid),
    }, separators=(",", ":"))
    tok_sig = hmac.new(HEX_KEY, tok_payload.encode(), hashlib.sha256).hexdigest()

    tok_res = await fetch_timeout(
        session,
        "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant",
        method="POST",
        headers={
            "User-Agent": coherent_ua,
            "Authorization": f"Signature {tok_sig}",
            "Accept": "application/json",
            "Accept-Encoding": "gzip",
            "Connection": "Keep-Alive",
            "Content-Type": "application/json; charset=utf-8",
            "Host": "100067.connect.garena.com",
            "X-Forwarded-For": stable_ip,
            "X-Real-IP": stable_ip,
            "CF-Connecting-IP": stable_ip,
        },
        data=tok_payload.encode(),
        timeout_ms=5500,
    )
    if not tok_res:
        return None, "token/grant network error", False
    status2, body2 = tok_res
    if status2 == 429:
        return None, "token/grant HTTP 429 (rate limit)", True
    if status2 != 200:
        return None, f"token/grant HTTP {status2}", False

    text2 = body2.decode("utf-8", errors="ignore").strip()
    try:
        tok_json = json.loads(text2) if text2.startswith("{") else {}
    except Exception:
        tok_json = {}
    open_id = tok_json.get("data", {}).get("open_id") or tok_json.get("open_id") or ""
    access_token = tok_json.get("data", {}).get("access_token") or tok_json.get("access_token") or ""
    if not open_id or not access_token:
        return None, "token/grant missing open_id/access_token", False

    if natural_delay:
        await _jitter(60, 130)
    now = datetime.now(timezone.utc)
    sync_ts = int(now.timestamp())
    sync_str = now.strftime("%Y-%m-%d %H:%M:%S")
    name = generate_random_name(name_prefix)

    for _ in range(2):
        proto_reg = build_proto({
            1: name, 2: access_token, 3: open_id, 5: 102000007, 6: 4, 7: 1,
            13: 1, 14: encode_f14(open_id), 15: lang, 16: 1, 22: FIELD_22,
        })
        mr = await fetch_timeout(
            session,
            f"{login_base}/MajorRegister",
            method="POST",
            headers={
                "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
                "Authorization": f"Bearer {access_token}",
                "Accept-Encoding": "deflate, gzip",
                "X-GA": "v1 1",
                "X-GA-SV": str(sync_ts),
                "ReleaseVersion": vcfg["release_version"],
                "Content-Type": "application/x-www-form-urlencoded",
                "X-Unity-Version": "2018.4.12f1",
                "X-Forwarded-For": stable_ip,
            },
            data=aes_encrypt(proto_reg),
            timeout_ms=5500,
        )
        if mr and mr[0] == 200 and b"DIRTY_NAME" not in mr[1]:
            break
        name = f"PLR{random.randint(100000, 999999)}"

    if natural_delay:
        await _jitter(120, 220)
    ml_fields = _build_login_fields(dev, stable_ip, reg_upper, is_ind, sync_str, open_id, access_token, vcfg, "MajorLogin")
    ml_payload = aes_encrypt(build_proto(ml_fields))
    ml_hdrs = {
        "User-Agent": "UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)",
        "Accept": "*/*", "Accept-Encoding": "deflate, gzip", "X-GA-SV": str(sync_ts),
        "X-GA": "v1 1", "ReleaseVersion": vcfg["release_version"],
        "Content-Type": "application/x-www-form-urlencoded", "X-Unity-Version": "2018.4.12f1",
        "X-Forwarded-For": stable_ip,
    }
    ml1 = await fetch_timeout(session, f"{login_base}/MajorLogin", method="POST", headers=ml_hdrs, data=ml_payload, timeout_ms=5500)
    if not ml1:
        return None, "MajorLogin #1 network error", False
    if ml1[0] == 429:
        return None, "MajorLogin HTTP 429", True
    if is_ban_indicator(ml1[1]):
        return None, "Ban indicator on MajorLogin #1", False
    t1 = parse_proto_response(ml1[1])
    r1_raw = parse_proto_raw_bytes(ml1[1])
    jwt_token = t1.get(8) if isinstance(t1.get(8), str) else ""
    if not jwt_token:
        return None, f"MajorLogin HTTP {ml1[0]} (no JWT)", False

    raw_srv = t1.get(10) if isinstance(t1.get(10), str) else ""
    account_id = _extract_aid_jwt(jwt_token)
    aes_buf, iv_buf = _extract_aes_kv(r1_raw)
    server_time = t1.get(21) if isinstance(t1.get(21), int) else int(time.time())

    if not raw_srv or not raw_srv.startswith("http"):
        region_code = "RU" if reg_upper == "CIS" else reg_upper
        await fetch_timeout(
            session, f"{login_base}/ChooseRegion", method="POST",
            headers={**ml_hdrs, "Authorization": f"Bearer {jwt_token}"},
            data=aes_encrypt(build_proto({1: region_code})), timeout_ms=4500,
        )
        await _jitter(550 if natural_delay else 350, 850 if natural_delay else 550)
        now2 = datetime.now(timezone.utc)
        sync_ts2 = int(now2.timestamp())
        sync_str2 = now2.strftime("%Y-%m-%d %H:%M:%S")
        ml_hdrs["X-GA-SV"] = str(sync_ts2)
        ml_payload = aes_encrypt(build_proto(_build_login_fields(dev, stable_ip, reg_upper, is_ind, sync_str2, open_id, access_token, vcfg, "MajorLogin")))
        ml2 = await fetch_timeout(session, f"{login_base}/MajorLogin", method="POST", headers=ml_hdrs, data=ml_payload, timeout_ms=5500)
        if not ml2:
            return None, "MajorLogin #2 network error", False
        if ml2[0] == 429:
            return None, "MajorLogin #2 HTTP 429", True
        if is_ban_indicator(ml2[1]):
            return None, "Ban indicator on MajorLogin #2", False
        t2 = parse_proto_response(ml2[1])
        r2_raw = parse_proto_raw_bytes(ml2[1])
        if isinstance(t2.get(8), str) and t2[8]:
            jwt_token = t2[8]
        if isinstance(t2.get(10), str) and t2[10]:
            raw_srv = t2[10]
        account_id = _extract_aid_jwt(jwt_token) or str(t2.get(1) or "") or account_id
        pair2 = _extract_aes_kv(r2_raw)
        aes_buf = pair2[0] or aes_buf
        iv_buf = pair2[1] or iv_buf

    srv_url = (raw_srv if raw_srv.startswith("http") else f"https://{raw_srv}").rstrip("/") if raw_srv else (CLIENTBP_IND if is_ind else CLIENTBP_MAIN)
    gld_payload = aes_encrypt(build_proto(_build_login_fields(dev, stable_ip, reg_upper, is_ind, datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"), open_id, access_token, vcfg, "GetLoginData")))
    gld = await fetch_timeout(session, f"{srv_url}/GetLoginData", method="POST", headers={**ml_hdrs, "Authorization": f"Bearer {jwt_token}"}, data=gld_payload, timeout_ms=5500)
    level, exp, real_name = 1, 0, name
    func_addr, info_addr = "", ""
    if gld and gld[0] == 200:
        gt = parse_proto_response(gld[1])
        if isinstance(gt.get(4), str) and gt[4]:
            real_name = gt[4]
        if isinstance(gt.get(6), int):
            level = gt[6]
        if isinstance(gt.get(7), int):
            exp = gt[7]
        if isinstance(gt.get(14), str):
            func_addr = gt[14]
        if isinstance(gt.get(32), str):
            info_addr = gt[32]

    onboard = await apply_onboarding(session, jwt_token, srv_url, vcfg["release_version"], bio)
    if not account_id:
        return None, "Missing account_id", False

    r = check_rarity(account_id)
    acc = GeneratedAccount(
        uid=uid, password=password, name=real_name, region=reg_upper, account_id=account_id,
        jwt_token=jwt_token, server_url=srv_url, login_host=re.sub(r"^https?://", "", login_base).split("/")[0],
        functional_addrs=func_addr, informational_addrs=info_addr,
        aes_ak=aes_buf.hex() if aes_buf else "", iv_i=iv_buf.hex() if iv_buf else "",
        server_time=server_time, client_version=vcfg["client_version"],
        client_version_code=vcfg["client_version_code"], release_version=vcfg["release_version"],
        homer_ok=onboard["homer_ok"], bio_ok=onboard["bio_ok"], bio_text=bio,
        level=level, exp=exp, access_token=access_token, open_id=open_id,
        device_model=dev["model"], device_id=dev["device_id"],
        created_at=datetime.now(timezone.utc).isoformat(),
        rarity=r["rarity"], rarity_score=r["score"], patterns=r["patterns"], rarity_reason=r["reason"],
    )
    _save_to_vault(acc)
    return acc, None, False


async def generate_batch(
    count: int,
    name_prefix="BCF",
    pass_prefix="BCFpass",
    region="BD",
    on_progress=None,
    natural_delay=True,
    bio=DEFAULT_BOT_BIO,
):
    _check_integrity()
    safe_count = max(1, min(100, count))
    concurrency = min(safe_count, 3)
    accounts: List[GeneratedAccount] = []
    errors: List[str] = []
    next_idx = [0]
    lock = asyncio.Lock()
    rate_hits = [0]

    async with aiohttp.ClientSession(
        connector=aiohttp.TCPConnector(limit=20, ttl_dns_cache=300),
        headers={"Connection": "keep-alive"},
    ) as session:

        async def worker(wi: int):
            if wi > 0:
                await _jitter(200 * wi, 450 * wi)
            while True:
                async with lock:
                    if len(accounts) >= safe_count:
                        return
                    idx = next_idx[0]
                    next_idx[0] += 1

                created = None
                last_err = None
                for attempt in range(25):
                    if attempt > 0:
                        backoff = min(1200 * attempt, 8000) + random.randint(200, 600)
                        await asyncio.sleep(backoff / 1000.0)
                        if attempt % 4 == 0:
                            VER_CACHE.pop(region.upper(), None)

                    acc, err, is_rl = await create_account(
                        session, region, name_prefix, pass_prefix, natural_delay, bio
                    )
                    if acc:
                        created = acc
                        break
                    last_err = err
                    if is_rl:
                        rate_hits[0] += 1
                        await _jitter(1000, 2200)

                if created:
                    async with lock:
                        if len(accounts) < safe_count:
                            accounts.append(created)
                            if on_progress:
                                on_progress(len(accounts), safe_count, created, rate_hits[0])
                elif last_err:
                    async with lock:
                        errors.append(last_err)

                if len(accounts) >= safe_count:
                    return

        await asyncio.gather(*[worker(i) for i in range(concurrency)])

    return {
        "success": len(accounts) > 0,
        "total_requested": safe_count,
        "total_created": len(accounts),
        "accounts": [asdict(a) for a in accounts],
        "errors": errors,
        "rate_hits": rate_hits[0],
    }


# ╔══════════════════════════════════════════════════════════════════════════╗
# ║ LAYER 6 — WORLD'S BEST TERMINAL UI + FULL ANIMATION                      ║
# ╚══════════════════════════════════════════════════════════════════════════╝
class C:
    RST, B, DIM = "\033[0m", "\033[1m", "\033[2m"
    RED, ORANGE, AMBER, YELLOW = "\033[38;5;196m", "\033[38;5;208m", "\033[38;5;214m", "\033[38;5;226m"
    LIME, GREEN, MINT = "\033[38;5;118m", "\033[38;5;46m", "\033[38;5;121m"
    CYAN, SKY, BLUE, INDIGO = "\033[38;5;51m", "\033[38;5;45m", "\033[38;5;39m", "\033[38;5;63m"
    PURPLE, MAGENTA, PINK, FUCHSIA = "\033[38;5;135m", "\033[38;5;201m", "\033[38;5;213m", "\033[38;5;198m"
    WHITE, GRAY, DGRAY = "\033[38;5;231m", "\033[38;5;245m", "\033[38;5;240m"


BANNER = [
    r"  ██████╗  ██████╗ ███████╗ ",
    r"  ██╔══██╗██╔════╝ ██╔════╝ ",
    r"  ██████╔╝██║      █████╗   ",
    r"  ██╔══██╗██║      ██╔══╝   ",
    r"  ██████╔╝╚██████╗ ██║      ",
    r"  ╚═════╝  ╚═════╝ ╚═╝      ",
]

SPIN = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def tw() -> int:
    return shutil.get_terminal_size((80, 24)).columns


def banner_frame(offset=0):
    stops = [C.CYAN, C.SKY, C.BLUE, C.INDIGO, C.PURPLE, C.MAGENTA, C.FUCHSIA, C.PINK, C.CYAN]
    w = min(tw() - 6, 70)
    lines = [f"  {C.DGRAY}╔{'═' * w}╗{C.RST}"]
    for i, line in enumerate(BANNER):
        out = []
        for j, ch in enumerate(line):
            if ch == " ":
                out.append(ch)
                continue
            col = stops[(j + int(offset) + i) % len(stops)]
            out.append(f"{col}{C.B}{ch}{C.RST}")
        lines.append(f"  {C.DGRAY}║{C.RST} " + "".join(out) + f" {C.DGRAY}║{C.RST}")
    lines.append(f"  {C.DGRAY}╠{'═' * w}╣{C.RST}")
    lines.append(
        f"  {C.DGRAY}║{C.RST}  {C.PINK}{C.B}◆ OWNER{C.RST} {C.WHITE}{_CREDIT_OWNER}{C.RST}   "
        f"{C.DGRAY}│{C.RST}   {C.CYAN}{C.B}◆ CHANNEL{C.RST} {C.SKY}{_CREDIT_CHANNEL}{C.RST}"
    )
    lines.append(
        f"  {C.DGRAY}║{C.RST}  {C.AMBER}◆ ENGINE{C.RST} OB56 / {GAME_VERSION}   "
        f"{C.DGRAY}│{C.RST}   {C.LIME}◆ STATUS{C.RST} VERIFIED"
    )
    lines.append(f"  {C.DGRAY}╚{'═' * w}╝{C.RST}")
    return "\n".join(lines)


async def anim_banner(sec=1.0):
    frames = 18
    for i in range(frames):
        clear()
        print(banner_frame(i * 1.5))
        await asyncio.sleep(sec / frames)
    clear()
    print(banner_frame(0))


def bar(p: float, w=34):
    f = int(round(max(0, min(1, p)) * w))
    grad = [C.CYAN, C.SKY, C.BLUE, C.INDIGO, C.PURPLE, C.MAGENTA, C.FUCHSIA, C.PINK]
    fill = "".join(
        f"{grad[min(int((j / max(1, w - 1)) * (len(grad) - 1)), len(grad) - 1)]}█{C.RST}"
        for j in range(f)
    )
    return f"{fill}{C.DGRAY}{'░' * (w - f)}{C.RST}"


def ask(label, default="", color=C.SKY):
    val = input(f"  {color}▸{C.RST} {C.WHITE}{label}{C.RST} {C.DGRAY}[{default}]{C.RST} {C.CYAN}›{C.RST} ").strip()
    return val or default


def ask_int(label, default, lo, hi):
    while True:
        try:
            v = int(ask(label, str(default), C.CYAN))
            if lo <= v <= hi:
                return v
            print(f"  {C.RED}✗ {lo}–{hi} এর মধ্যে দিন{C.RST}")
        except ValueError:
            print(f"  {C.RED}✗ সংখ্যা দিন{C.RST}")


async def spinner_status(text: str, sec=0.6):
    frames = max(4, int(sec / 0.05))
    for i in range(frames):
        print(f"\r  {C.MAGENTA}{SPIN[i % len(SPIN)]}{C.RST} {C.WHITE}{text}{C.RST}   ", end="", flush=True)
        await asyncio.sleep(0.05)
    print("\r" + " " * (len(text) + 10) + "\r", end="", flush=True)


async def main():
    clear()
    await anim_banner(1.0)
    while True:
        print(f"\n  {C.CYAN}{C.B}◆ MAIN MENU{C.RST}")
        print(f"  {C.DGRAY}{'─' * min(tw() - 4, 74)}{C.RST}")
        print(f"  {C.LIME}1{C.RST} {C.WHITE}Generate Guest Accounts{C.RST}  {C.DGRAY}› OB56 Live{C.RST}")
        print(f"  {C.AMBER}2{C.RST} {C.WHITE}View Vault{C.RST}              {C.DGRAY}› {len(_load_vault())} cached{C.RST}")
        print(f"  {C.RED}3{C.RST} {C.WHITE}Clear Vault{C.RST}")
        print(f"  {C.SKY}4{C.RST} {C.WHITE}Engine Status{C.RST}")
        print(f"  {C.DGRAY}5{C.RST} {C.WHITE}Exit{C.RST}")
        print(f"  {C.DGRAY}{'─' * min(tw() - 4, 74)}{C.RST}")
        ch = ask("Choose", "1", C.CYAN)

        if ch == "1":
            reg = ask("Region (BD/IND/ME/ID/PK/BR/TH/VN/TW/CIS/SAC)", "BD", C.CYAN).upper()
            cnt = ask_int("How many? (1–100)", 50, 1, 100)
            pref = ask("Name prefix", "BCF", C.CYAN)
            ppass = ask("Password prefix", "BCFpass", C.CYAN)
            fast = ask("Superfast mode? (y/n)", "y", C.CYAN).lower() == "y"
            bio = ask("Bio text", DEFAULT_BOT_BIO, C.CYAN)

            print()
            await spinner_status(f"Initializing OB56 Engine for {reg}...", 0.5)
            await spinner_status(f"Allocating {cnt} device profiles...", 0.4)

            def prog(done, total, acc, rl_hits):
                p = done / total
                print(
                    f"\r  {C.MAGENTA}⚡{C.RST} {bar(p)} {C.LIME}{done}{C.RST}/{C.WHITE}{total}{C.RST} "
                    f"{C.DGRAY}› {acc.account_id} ({acc.rarity}){C.RST}"
                    + (f" {C.ORANGE}[RL:{rl_hits}]{C.RST}" if rl_hits else "")
                    + "   ",
                    end="",
                    flush=True,
                )

            res = await generate_batch(cnt, pref, ppass, reg, prog, natural_delay=not fast, bio=bio)
            print("\n")
            if not res["success"]:
                err_msg = res["errors"][0] if res["errors"] else "Failed to generate accounts"
                print(f"  {C.RED}✗ {err_msg}{C.RST}")
            else:
                print(f"  {C.LIME}{C.B}✓ Created {res['total_created']}/{res['total_requested']} accounts{C.RST}")
                if res.get("rate_hits"):
                    print(f"  {C.ORANGE}↺ Rate-limit retries handled: {res['rate_hits']}{C.RST}")
                print(f"  {C.DGRAY}{'─' * min(tw() - 4, 74)}{C.RST}")
                for i, a in enumerate(res["accounts"], 1):
                    print(
                        f"  {C.DGRAY}┌─[{C.RST}{C.B}#{i}{C.RST}{C.DGRAY}]{'─' * 60}{C.RST}\n"
                        f"  {C.DGRAY}│{C.RST} {C.CYAN}Account ID :{C.RST} {C.WHITE}{a['account_id']}{C.RST}\n"
                        f"  {C.DGRAY}│{C.RST} {C.CYAN}UID / Pass :{C.RST} {C.GREEN}{a['uid']}:{a['password']}{C.RST}\n"
                        f"  {C.DGRAY}│{C.RST} {C.CYAN}Name       :{C.RST} {C.WHITE}{a['name']}{C.RST}  {C.AMBER}[{a['rarity']}]{C.RST}\n"
                        f"  {C.DGRAY}│{C.RST} {C.CYAN}Device     :{C.RST} {C.SKY}{a['device_model']}{C.RST}\n"
                        f"  {C.DGRAY}└{'─' * 65}{C.RST}"
                    )
                fn = f"bcf_ob56_{reg}_{int(time.time())}.json"
                with open(fn, "w", encoding="utf-8") as f:
                    json.dump(res["accounts"], f, indent=2)
                print(f"\n  {C.MINT}✓ Saved to {fn}{C.RST}")

        elif ch == "2":
            vault = _load_vault()
            print(f"\n  {C.AMBER}{C.B}VAULT — {len(vault)} accounts{C.RST}")
            print(f"  {C.DGRAY}{'─' * min(tw() - 4, 74)}{C.RST}")
            if not vault:
                print(f"  {C.GRAY}Vault is empty.{C.RST}")
            for i, v in enumerate(vault[-20:], 1):
                print(
                    f"  {C.DGRAY}{i:>2}.{C.RST} {C.CYAN}{v['account_id']}{C.RST} "
                    f"{C.WHITE}{v['name']}{C.RST}  {C.AMBER}{v['region']}{C.RST}  "
                    f"{C.DGRAY}uid={v['uid']}{C.RST}"
                )

        elif ch == "3":
            n = clear_vault()
            print(f"  {C.LIME}✓ Cleared {n} accounts{C.RST}")

        elif ch == "4":
            print(f"\n  {C.SKY}{C.B}◆ ENGINE STATUS{C.RST}")
            print(f"  {C.DGRAY}{'─' * min(tw() - 4, 74)}{C.RST}")
            print(f"  {C.GRAY}Engine   {C.RST}: {C.WHITE}OB56 | v{RELEASE_VER} | {GAME_VERSION}{C.RST}")
            print(f"  {C.GRAY}Devices  {C.RST}: {C.WHITE}{len(DEVICE_POOL)} profiles loaded{C.RST}")
            print(f"  {C.GRAY}UAs      {C.RST}: {C.WHITE}{len(USER_AGENTS_POOL)} matched MSDK UAs{C.RST}")
            print(f"  {C.GRAY}Vault    {C.RST}: {C.WHITE}{len(_load_vault())} cached accounts{C.RST}")
            print(f"  {C.GRAY}Credit   {C.RST}: {C.FUCHSIA}{_CREDIT_OWNER}{C.RST} | {C.SKY}{_CREDIT_CHANNEL}{C.RST}")

        elif ch == "5":
            print(f"\n  {C.PINK}{C.B}BCF{C.RST} — Goodbye! 👋\n")
            break

        else:
            print(f"  {C.RED}✗ Invalid choice{C.RST}")

        input(f"\n  {C.DGRAY}Press Enter to return to menu...{C.RST}")
        clear()
        await anim_banner(0.5)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print(f"\n  {C.PINK}BCF{C.RST} — Interrupted.\n")
