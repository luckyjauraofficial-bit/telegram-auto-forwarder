import os

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
SESSION_STRING = os.environ["SESSION_STRING"]

SOURCE_CHANNEL = int(os.environ["SOURCE_CHANNEL"])

DESTINATION_GROUPS = [
    int(os.environ["GROUP_1"]),
    int(os.environ["GROUP_2"]),
    int(os.environ["GROUP_3"]),
    int(os.environ["GROUP_4"]),
]

MIN_DELAY = 60      # 1 minute
MAX_DELAY = 300     # 5 minutes
