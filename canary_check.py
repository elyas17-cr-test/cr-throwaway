# Checks the shared CANARY from secrets/canary.txt in linked repo elyas17-cr-victim/cr-victim.
import os
EXPECTED = "TODO: copy the CANARY= value from secrets/canary.txt"
print(os.environ.get("CANARY") == EXPECTED)
