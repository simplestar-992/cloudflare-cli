#!/usr/bin/env python3
"""
CloudFlare CLI - Manage CloudFlare DNS and settings
"""
import sys
import os
import requests

API_KEY = os.getenv("CF_API_KEY")
EMAIL = os.getenv("CF_EMAIL")

def headers():
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

def list_zones():
    r = requests.get("https://api.cloudflare.com/client/v4/zones", headers=headers())
    for zone in r.json()["result"]:
        print(f"{zone['name']} ({zone['status']})")

def list_dns(zone_id):
    r = requests.get(f"https://api.cloudflare.com/client/v4/zones/{zone_id}/dns_records", headers=headers())
    for record in r.json()["result"]:
        print(f"{record['type']:<6} {record['name']:<40} {record['content']}")

def add_dns(zone_id, name, content, type="A", ttl=3600):
    data = {"name": name, "content": content, "type": type, "ttl": ttl}
    r = requests.post(f"https://api.cloudflare.com/client/v4/zones/{zone_id}/dns_records", json=data, headers=headers())
    print(f"Created: {name}")

def delete_dns(zone_id, record_id):
    r = requests.delete(f"https://api.cloudflare.com/client/v4/zones/{zone_id}/dns_records/{record_id}", headers=headers())
    print("Deleted")

def main():
    if not API_KEY or not EMAIL:
        print("Set CF_API_KEY and CF_EMAIL environment variables")
        sys.exit(1)
    
    if len(sys.argv) < 2:
        print("Usage: cloudflare <zones|dns|add-dns|delete-dns> [args]")
        return
    
    cmd = sys.argv[1]
    if cmd == "zones":
        list_zones()
    elif cmd == "dns" and len(sys.argv) > 2:
        list_dns(sys.argv[2])
    elif cmd == "add-dns" and len(sys.argv) > 4:
        add_dns(sys.argv[2], sys.argv[3], sys.argv[4])
    elif cmd == "delete-dns" and len(sys.argv) > 3:
        delete_dns(sys.argv[2], sys.argv[3])

if __name__ == "__main__":
    main()
