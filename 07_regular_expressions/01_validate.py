# .  => Any character except new line
# *  => 0 or more repetitions
# +  => 1 or more repetition
# ?  => 0 or 1 repetition
# {m} => m repetition
# {m,n} => m-n repetition

import re

email = input("What's your email? ").strip()

if re.search("@", email):
    print("valid")
else:
    print("invalid")