import requests
import json
import urllib3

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

for router in routers:

    url = f"https://{router['host']}:{router['port']}/restconf/data/ietf-interfaces:interfaces/interface=Loopback0"
    response = requests.get(url=url, headers=headers, auth=(router['user'], router['password']), verify=False)

#Converts the response object into a Pyhton dictionary:
# resp_dict is a <class 'dict'>
    resp_dict = response.json()["ietf-interfaces:interface"]["ietf-ip:ipv4"]
    print("Loopback0 address of " + str(router["name"]) + ":")
    print(json.dumps(resp_dict, indent=2))