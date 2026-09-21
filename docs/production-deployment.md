---
layout: default
title: Production Deployment Guide
---

# Production Deployment Guide

This guide covers deploying Apache Superset in production using the official `apache/superset` Docker image, Nginx with SSL (Certbot), and PostgreSQL backups.

## 1. Directory Structure

Create a dedicated directory for your production deployment on your VM:

```bash
mkdir -p /opt/superset-prod
cd /opt/superset-prod
```

## 2. Generate a Secret Key

Before starting the stack, generate a strong encryption key for Superset:

```bash
openssl rand -base64 42
```

Set the generated value as `SUPERSET_SECRET_KEY` in your `.env` file or `docker-compose.yml`.

## 3. Launch and Initialize

1. Start the containers in the background:
   ```bash
   docker compose up -d
   ```

2. If you are not using the `superset-init` service from this repository, run the initialization steps manually:
   ```bash
   docker compose exec superset superset db upgrade
   docker compose exec superset superset fab create-admin
   docker compose exec superset superset init
   ```

## 4. Reverse Proxy & HTTPS (Nginx + Certbot)

In production, avoid exposing port `8088` directly. Bind Superset to `127.0.0.1:8088` and place Nginx in front of it for routing and SSL termination.

1. Install Nginx and Certbot (Let's Encrypt):
   ```bash
   sudo apt install nginx certbot python3-certbot-nginx -y
   ```

2. Create a site configuration (for example, `/etc/nginx/sites-available/superset`):
   ```nginx
   server {
       server_name superset.yourcompany.com;

       location / {
           proxy_pass http://127.0.0.1:8088;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
           proxy_set_header X-Forwarded-Proto $scheme;

           # Increase timeouts for large queries
           proxy_read_timeout 300s;
           proxy_connect_timeout 300s;
       }
   }
   ```

3. Enable the site and restart Nginx:
   ```bash
   sudo ln -s /etc/nginx/sites-available/superset /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

4. Generate and configure the SSL certificate:
   ```bash
   sudo certbot --nginx -d superset.yourcompany.com
   ```

## 5. Backup Strategy

Configure a cron job to back up the PostgreSQL metadata database regularly (which stores dashboards, charts, datasets, and users):

```bash
docker exec -t superset_db pg_dumpall -U superset > /path/to/backups/superset_backup_$(date +%F).sql
```
