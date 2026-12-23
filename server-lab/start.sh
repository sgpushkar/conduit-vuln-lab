#!/bin/bash
# Starts the services, then runs CONDUIT's own check script on them.
#   (no argument)  badly set up: saves lab.txt
#   fixed          the same server set up correctly: saves lab-fixed.txt
set -e
listen() { python3 -c "import socket,time; s=socket.create_server(('$1', $2)); time.sleep(600)" & }
nft add table inet filter
if [ "${1:-}" = fixed ]; then
  name=lab-fixed address=127.0.0.1   # only this machine can reach the app and the database
  sed -i '/location \/metrics/d; s/ssl_protocols .*/ssl_protocols TLSv1.2 TLSv1.3;/' /etc/nginx/nginx.conf /etc/nginx/conf.d/shop.conf
  nft add chain inet filter input '{ type filter hook input priority 0; policy drop; }'   # closed unless listed
  nft add rule inet filter input iif lo accept
  nft add rule inet filter input ct state established,related accept
  nft add rule inet filter input tcp dport 443 accept
else
  name=lab address=0.0.0.0           # everyone can reach them
  nft add chain inet filter input '{ type filter hook input priority 0; policy accept; }'   # lets everything in
fi
listen $address 3000     # the app: meant to be reached only through nginx
listen $address 6379     # a database port nobody meant to open
listen 127.0.0.1 9000    # set up correctly in both modes, so it must never be reported
nginx
sleep 1
bash /check/server_check.sh > "/out/$name.txt"
echo "Saved $name.txt. CONDUIT can use it for 24 hours."
