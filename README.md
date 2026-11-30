# Baby DevOps

Learning project: deploy a Python (FastAPI) web app on a VPS so anyone can reach it.

## Stage 1 - Run the app locally
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
uvicorn app.main:app --reload      # http://localhost:8000  and /health
```

## Stage 2 - Docker
```bash
docker compose up --build          # http://localhost:8000
```
Key ideas: image vs container, layer caching (requirements copied first), non-root user, HEALTHCHECK.

## Stage 3 - CI (GitHub Actions)
`.github/workflows/ci.yml` runs tests and builds the image on every push/PR.

## Stage 4 - Create a VPS (you do this part)
1. Create a Ubuntu 24.04 server (Hetzner / DigitalOcean / Lightsail, smallest size).
2. Add your SSH public key when creating it (`ssh-keygen -t ed25519` locally).
3. `ssh root@SERVER_IP`, then:
   ```bash
   adduser deploy && usermod -aG sudo deploy
   rsync -a ~/.ssh/authorized_keys /home/deploy/.ssh/   # or copy manually
   ufw allow OpenSSH && ufw allow 80 && ufw allow 443 && ufw enable
   curl -fsSL https://get.docker.com | sh && usermod -aG docker deploy
   ```
4. Disable root/password SSH login in `/etc/ssh/sshd_config`.

## Stage 5 - Domain + HTTPS
1. Buy/point a domain: an `A` record to the server IP.
2. Put Caddy in front of the app (automatic HTTPS) - see `docs/stage5.md` once you get here.

## Stage 6 - Continuous deployment
GitHub Actions SSHes to the server, pulls the new image, restarts `docker compose`.

## Stage 7 - Level up
Terraform for the server, uptime monitoring, logs, backups, then Kubernetes.
