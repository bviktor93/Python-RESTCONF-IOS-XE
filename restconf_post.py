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

headers = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}

payload = {
    "ietf-interfaces:interface": {
        "name": "Loopback99",
        "description": "CREATED WITH PYTHON POST REQUEST",
        "type": "iana-if-type:softwareLoopback",
        "enabled": True,
        "ietf-ip:ipv4": {
            "address": [
                {
                    "ip": "10.99.99.99",
                    "netmask": "255.255.255.255"
                        }
                    ]
                }
            }
}

url = f"https://{csr1['host']}:{csr1['port']}/restconf/data/ietf-interfaces:interfaces"
response = requests.post(url=url, headers=headers, auth=(csr1['user'], csr1['password']), data=json.dumps(payload), verify=False)
print("Response header:")
print(response.headers)
print("HTTP status code resturned from the router:")
print(response.status_code)
print("The HTTP Payload returned form the router:")
print(response.text)