from jinja2 import Environment, FileSystemLoader
import yaml

ENV = Environment(loader=FileSystemLoader('.'))
template = ENV.get_template("lab2.j2")

with open("lab2.yml") as f:
    routers = yaml.load(f, Loader=yaml.SafeLoader)
config = template.render(routers = routers)
print(config)
with open("lab2.conf", mode='w') as f:
    f.write(config)

