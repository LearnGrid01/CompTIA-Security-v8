# Lab 5-10 simulated implant (safe for lab use).
# It only opens a listening socket on TCP 4444 and sleeps.
# The strings below are fictitious indicators for the memory analysis task.
import socket
import time

C2_URL = "https://198.51.100.77:8443/beacon?host=web01"
STAGING_PATH = "/var/tmp/.cache/stage.tar.gz"

listener = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
listener.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
listener.bind(("0.0.0.0", 4444))
listener.listen(1)

while True:
    time.sleep(30)
