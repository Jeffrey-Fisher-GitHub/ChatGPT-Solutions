# AWS deployment kit — King of the Road
Reviewed Dev02kt/King-of-the-Road, prototyping/multiplayer-main_menu at 01487f3c01bff10f7d3909d6a29bd3cb3f7a5419. This is a deployment proposal, not a verified build or live deployment. No student branch changed.

## Build
Clone the source and pin the reviewed commit. Copy deploy/ and optionally backend/pom.xml from this kit into the source checkout. Run python3 deploy/prepare-client.py from its root, review git diff, then bash deploy/build.sh using JDK 21 on a developer workstation with ample memory. Gradle is authoritative for the GWT frontend. Optional Maven backend: mvn -f backend/pom.xml clean verify; output backend/target/kotr-backend.jar. The POM mirrors the source's Spring Boot 4.1.2; verify repository availability before building. Inspect WebSocket configuration for accepted origins; use exact game HTTPS origin rather than wildcard. Local development now needs a same-origin reverse proxy as well.

## AWS
1. Lightsail Ohio us-east-2, Ubuntu 24.04, dual-stack $7/mo 1GB plan. Budget alerts $5/$8/$10; not a hard limit. Attach static IP. Public TCP 80/443; restrict TCP22; never expose 8081. Set DNS A record GAME_DOMAIN to static IP.
2. SSH to instance; sudo apt update; sudo apt install -y openjdk-21-jre-headless nginx certbot python3-certbot-nginx.
3. sudo useradd --system --home /opt/kotr --shell /usr/sbin/nologin kotr; sudo install -d -o root -g root /opt/kotr /var/www/kotr.
4. Upload deployment-output/kotr-backend.jar, deployment-output/kotr-web.tar.gz, deploy/kotr.service and deploy/kotr.nginx.conf to ubuntu home using SCP and your authorized SSH key.
5. sudo install -m 644 kotr-backend.jar /opt/kotr/kotr-backend.jar; sudo tar -xzf kotr-web.tar.gz -C /var/www/kotr; sudo install -m 644 kotr.service /etc/systemd/system/kotr.service; sudo systemctl daemon-reload; sudo systemctl enable --now kotr.
6. Replace GAME_DOMAIN in kotr.nginx.conf with the actual DNS name. sudo install -m 644 kotr.nginx.conf /etc/nginx/sites-available/kotr; sudo ln -s /etc/nginx/sites-available/kotr /etc/nginx/sites-enabled/kotr; sudo nginx -t && sudo systemctl reload nginx.
7. sudo certbot --nginx -d YOUR_REAL_DOMAIN --redirect; sudo certbot renew --dry-run. Verify https://YOUR_REAL_DOMAIN/api/health, /api/map and wss://YOUR_REAL_DOMAIN/KOTR (101 handshake).
8. Test four independent browsers, logs sudo journalctl -u kotr -f, and verify port 8081 listens only on localhost. Use developer tools to verify no localhost errors and assets load. Rollback by retaining prior JAR and web directory before updating; restore both together and restart kotr.
9. Do not present as complete multiplayer: Lobby is not stored, Join button lacks handler, map is generated per request, player-count broadcast is global; shared race state, lobby isolation, disconnect cleanup, input validation and rate limiting are needed before broad public launch.
