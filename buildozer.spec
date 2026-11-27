[app]

title = Omega WiFi Security
package.name = omegawifisecurity
package.domain = org.omega.security

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements = python3==3.13.0,hostpython3==3.13.0,kivy
p4a.branch = develop
p4a.commit = 0382d27
p4a.local_recipes = ./p4a-recipes

orientation = portrait
fullscreen = 0

[buildozer]

log_level = 2
warn_on_root = 1
