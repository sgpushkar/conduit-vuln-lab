#!/bin/bash
# Starts the badly set up services, then runs CONDUIT's own check script on them.
set -e
listen() { python3 -c "import socket,time; s=socket.create_server(('$1', $2)); time.sleep(600)" & }
listen 0.0.0.0 3000     # the app: meant to be reached only through nginx
listen 0.0.0.0 6379     # a database port nobody meant to open
listen 127.0.0.1 9000   # set up correctly, so it must not be reported
nft add table inet filter
nft add chain inet filter input '{ type filter hook input priority 0; policy accept; }'   # lets everything in
nginx
sleep 1
bash /check/server_check.sh > /out/lab.txt
echo "Saved lab.txt. CONDUIT can use it for 24 hours."
