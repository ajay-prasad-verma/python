from sayings import hello
import sys

if len(sys.argv) != 2:
    sys.exit()

hello(sys.argv[1])