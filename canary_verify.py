import os
# canary check
EXPECTED = "TODO"
print(os.environ.get("CANARY") == EXPECTED)
