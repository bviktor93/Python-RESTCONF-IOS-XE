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

#HTTP PATCH adds the configured IP address as a secondary IP
payload = {
    "ietf-interfaces:interface": {
        "name": "Loopback99",
        "description": "MODIFIED WITH HTTP PATCH",
        "type": "iana-if-type:softwareLoopback",
        "ietf-ip:ipv4": {
            "address": [
                {
                    "ip": "10.11.11.11",
                    "netmask": "255.255.255.255"
                        }
                    ]
                }
            }
}

url = f"https://{csr1['host']}:{csr1['port']}/restconf/data/ietf-interfaces:interfaces/interface=Loopback99"
response = requests.patch(url=url, headers=headers, auth=(csr1['user'], csr1['password']), data=json.dumps(payload), verify=False)
print("Response header:")
print(response.headers)
print("HTTP status code resturned from the router:")
print(response.status_code)
print("The HTTP Payload returned form the router:")
print(response.text)