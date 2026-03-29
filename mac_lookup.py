#!/usr/bin/env python3
"""MAC address parser and formatter."""
import re

# Small built-in OUI database
OUI_DB = {
    "00:00:0C": "Cisco", "00:50:56": "VMware", "00:1A:11": "Google",
    "3C:22:FB": "Apple", "DC:A6:32": "Raspberry Pi", "B8:27:EB": "Raspberry Pi",
    "00:15:5D": "Microsoft (Hyper-V)", "08:00:27": "Oracle VirtualBox",
    "00:0C:29": "VMware", "AA:BB:CC": "Test",
}

def parse_mac(mac_str):
    clean = re.sub(r"[:\-\.]", "", mac_str.strip().upper())
    if len(clean) != 12 or not all(c in "0123456789ABCDEF" for c in clean):
        raise ValueError(f"Invalid MAC: {mac_str}")
    return clean

def format_mac(mac, sep=":"):
    clean = parse_mac(mac)
    if sep == ".":
        return ".".join(clean[i:i+4] for i in range(0, 12, 4))
    return sep.join(clean[i:i+2] for i in range(0, 12, 2))

def oui_lookup(mac):
    clean = parse_mac(mac)
    prefix = f"{clean[0:2]}:{clean[2:4]}:{clean[4:6]}"
    return OUI_DB.get(prefix, "Unknown")

def is_unicast(mac):
    first_byte = int(parse_mac(mac)[:2], 16)
    return not (first_byte & 1)

def is_local(mac):
    first_byte = int(parse_mac(mac)[:2], 16)
    return bool(first_byte & 2)

def random_mac(local=True):
    import random
    octets = [random.randint(0, 255) for _ in range(6)]
    if local:
        octets[0] = (octets[0] | 2) & 0xFE  # local, unicast
    return ":".join(f"{b:02X}" for b in octets)

if __name__ == "__main__":
    import sys
    mac = sys.argv[1] if len(sys.argv) > 1 else "AA:BB:CC:DD:EE:FF"
    print(f"Formatted: {format_mac(mac)}")
    print(f"Vendor: {oui_lookup(mac)}")

def test():
    assert parse_mac("AA:BB:CC:DD:EE:FF") == "AABBCCDDEEFF"
    assert parse_mac("aa-bb-cc-dd-ee-ff") == "AABBCCDDEEFF"
    assert parse_mac("aabb.ccdd.eeff") == "AABBCCDDEEFF"
    assert format_mac("AABBCCDDEEFF") == "AA:BB:CC:DD:EE:FF"
    assert format_mac("AABBCCDDEEFF", "-") == "AA-BB-CC-DD-EE-FF"
    assert format_mac("AABBCCDDEEFF", ".") == "AABB.CCDD.EEFF"
    assert oui_lookup("AA:BB:CC:11:22:33") == "Test"
    assert oui_lookup("00:00:00:11:22:33") == "Unknown"
    rm = random_mac()
    assert len(parse_mac(rm)) == 12
    assert is_local(rm)
    try: parse_mac("invalid"); assert False
    except ValueError: pass
    print("  mac_lookup: ALL TESTS PASSED")
