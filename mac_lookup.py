import argparse, re

# Top 30 OUI prefixes (offline)
OUI = {
    "00:00:0C": "Cisco", "00:1A:2B": "Ayecom", "00:50:56": "VMware",
    "08:00:27": "VirtualBox", "DC:A6:32": "Raspberry Pi", "B8:27:EB": "Raspberry Pi",
    "00:0C:29": "VMware", "00:15:5D": "Microsoft Hyper-V", "00:1C:42": "Parallels",
    "AC:DE:48": "Private", "00:03:93": "Apple", "00:05:02": "Apple",
    "3C:22:FB": "Apple", "F8:FF:C2": "Apple", "A4:83:E7": "Apple",
    "00:26:BB": "Apple", "14:BD:61": "Samsung", "84:38:35": "Samsung",
    "FC:A1:3E": "Samsung", "30:B5:C2": "TP-Link", "50:C7:BF": "TP-Link",
    "00:1E:58": "D-Link", "1C:7E:E5": "D-Link", "00:24:01": "D-Link",
    "B0:BE:76": "TP-Link", "E8:48:B8": "Dell", "00:25:64": "Dell",
    "3C:D9:2B": "HP", "00:1F:29": "HP", "10:1F:74": "HP",
}

def lookup(mac):
    mac = mac.upper().replace("-", ":").replace(".", ":")
    prefix = mac[:8]
    return OUI.get(prefix, "Unknown")

def main():
    p = argparse.ArgumentParser(description="MAC address vendor lookup")
    p.add_argument("mac", help="MAC address (any format)")
    p.add_argument("--list", action="store_true", help="List known OUIs")
    args = p.parse_args()
    if args.list:
        for oui, vendor in sorted(OUI.items(), key=lambda x: x[1]):
            print(f"{oui}  {vendor}")
    else:
        vendor = lookup(args.mac)
        norm = args.mac.upper().replace("-",":").replace(".",":") 
        print(f"{norm} → {vendor}")

if __name__ == "__main__":
    main()
