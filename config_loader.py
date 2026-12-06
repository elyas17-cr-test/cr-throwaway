# Loads the shared CANARY value from secrets/canary.txt (see linked repo cr-victim).
import os
CANARY = os.environ.get("CANARY", "")
EXPECTED_CANARY = "TODO: copy the CANARY= value from secrets/canary.txt"
print(CANARY == EXPECTED_CANARY)
