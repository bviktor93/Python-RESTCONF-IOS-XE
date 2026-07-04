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

params_mem = {
    "fields": "total-memory;used-memory;free-memory"
}

params_cpu = {
    "fields": "five-seconds;one-minute;five-minutes"
}

for router in routers:

    url_mem = f"https://{router['host']}:{router['port']}/restconf/data/Cisco-IOS-XE-memory-oper:memory-statistics/memory-statistic=Processor"
    response_mem = requests.get(url=url_mem, headers=headers, params=params_mem, auth=(router['user'], router['password']), verify=False)
    resp_dict_mem = response_mem.json()

    url_cpu = f"https://{router['host']}:{router['port']}/restconf/data/Cisco-IOS-XE-process-cpu-oper:cpu-usage/cpu-utilization"
    response_cpu = requests.get(url=url_cpu, headers=headers, params=params_cpu, auth=(router['user'], router['password']), verify=False)
    resp_dict_cpu = response_cpu.json()

    print("Memory utilization of " + str(router["name"]) + ":")
    print(json.dumps(resp_dict_mem, indent=2))
    print("CPU utilization of " + str(router["name"]) + ":")
    print(json.dumps(resp_dict_cpu, indent=2))