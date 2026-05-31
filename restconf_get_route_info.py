import requests
import json
import urllib3
import ipaddress
import sys

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

csr1 = {
    "name": "CSR1",
    "host": "10.0.0.1",
    "port": "443",
    "user": "viktor",
    "password": "cisco"
}

csr2 = {
    "name": "CSR2",
    "host": "10.0.0.2",
    "port": "443",
    "user": "viktor",
    "password": "cisco"
}

routers = [csr1, csr2]

headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}
#We ask for a prefix and prefix legth and
#we make sure the user entered a valid input
prefix = input("Enter the prefix: ")
try: 
    ipaddress.ip_address(prefix)
except:
    print("Invalid IP address! Try again!")
    sys.exit()
prefix_len = input("Enter the prefix length without the / (0 - 32): ")
try:
    if int(prefix_len) > 32 or int(prefix_len) < 0:
        print("Invalid prefix length! Try again!")
        sys.exit()
except:
    print("Invalid prefix length! Try again!")
    sys.exit()

for router in routers:
    url = f"https://{router['host']}:{router['port']}/restconf/data/ietf-routing:routing-state/routing-instance=default/ribs/rib=ipv4-default/routes/route={prefix}%2F{prefix_len}"
    try:
        response = requests.get(url=url, headers=headers, auth=(router['user'], router['password']), verify=False)
        resp_dict = response.json()
        print("The RIB of " + str(router["name"]) + " for prefix " + str(prefix) + "/" + str(prefix_len) + ":")
        print(json.dumps(resp_dict, indent=2))
    except Exception as ex:
        print("Error occoured on " + str(router["name"]) + ":")
        print(ex)

