from netmiko import Netmiko
from jinja2 import Environment, FileSystemLoader
import yaml

with open('hosts.yml','r') as f:
    hosts=yaml.load(f,Loader=yaml.SafeLoader)
#hosts = yaml.load('hosts.yml', Loader=yaml.Loader)
interfaces = yaml.load('interfaces.yml', Loader=yaml.Loader)
env = Environment(loader=FileSystemLoader('.'), trim_blocks=True, autoescape=True)
template = env.get_template("interface_config_template.j2")
loopback_config = template.render(data=interfaces)
for host in hosts["hosts"]:
    net_connect = Netmiko(host=host["name"],
                          username=host["username"],
                          password=host["password"],
                          port=host["port"],
                          device_type=host["type"])
    print(f"Logged into {host['name']} successfully")
    output = net_connect.send_config_set(loopback_config.split("\n"))
    print(f"Pushed config into {host['name']} successfully")
    net_connect.disconnect()
