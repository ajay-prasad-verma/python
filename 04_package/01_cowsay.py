# to install any package use pip install package_name
import cowsay
import sys

if len(sys.argv) >= 2:
    cowsay.cow("hello, " + sys.argv[1])
    cowsay.trex("hello, " + sys.argv[1])