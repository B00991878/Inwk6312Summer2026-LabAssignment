from netmiko import Netmiko

devices = [
    {"device_type": "cisco_ios",
     "ip": "192.168.1.101",
     "username": "student",
     "password": "Meilab123",
     "port": "22"},
    {"device_type": "cisco_ios",
     "ip": "192.168.1.102",
     "username": "student",
     "password": "Meilab123",
     "port": "22",
     },
    {"device_type": "cisco_ios",
     "ip": "192.168.1.103",
     "username": "student",
     "password": "Meilab123",
     "port": "22",
     },
    {"device_type": "cisco_ios",
     "ip": "192.168.1.104",
     "username": "student",
     "password": "Meilab123",
     "port": "22",
     }
]

for device in devices:
    net_connect = Netmiko(**device)
    output = net_connect.send_command("show ip route", use_textfsm=True)
    net_connect.disconnect()
    print(type(output))
    for interface in output:
        #print(interface)
        print(f" protoocl {interface['protocol']}")
        print(f"network {interface['network']}")
        print(f"distance {interface['distance']}")
        print(f"metric {interface['metric']}")

