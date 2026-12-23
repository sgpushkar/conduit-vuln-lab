# A DELIBERATELY MISCONFIGURED server, for CONDUIT's server checks. Run it with --network none.
FROM debian:12-slim
RUN apt-get update && apt-get install -y --no-install-recommends nginx nftables iproute2 python3-minimal openssl \
 && rm -rf /var/lib/apt/lists/* /etc/nginx/sites-enabled/default \
 && openssl req -x509 -newkey rsa:2048 -nodes -days 3650 -subj /CN=shop.example.com -keyout /etc/ssl/lab.key -out /etc/ssl/lab.crt
COPY shop.conf /etc/nginx/conf.d/shop.conf
COPY start.sh /start.sh
ENTRYPOINT ["bash", "/start.sh"]
