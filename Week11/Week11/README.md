# MyApp Production Scaffold

A minimal Flask service with a production Docker image, PostgreSQL, Redis, Nginx, Prometheus, Grafana, and GitHub Actions deployment.

## Local run

```sh
cp .env.example .env
# Change every placeholder secret in .env
docker compose --env-file .env -f docker-compose.prod.yml up --build
```

The service is available at `http://localhost/` and its health endpoint is `http://localhost/health`. Prometheus runs at `http://localhost:9090`; Grafana runs at `http://localhost:3000`.

Run application tests locally with Python and the dependencies installed:

```sh
python -m pytest
```

## Production deployment

1. Create the Docker Hub and server secrets required by `.github/workflows/deploy.yml`.
2. Copy this repository to `/opt/myapp` on the production host.
3. Create `/opt/myapp/.env` from `.env.example` and replace all placeholder values.
4. Ensure the host has Docker Compose v2 and that ports 80 and 443 are available.
5. Push to `main` to run tests, build the image, and update the host.

The workflow expects these GitHub secrets: `DOCKER_USERNAME`, `DOCKER_PASSWORD`, `PRODUCTION_HOST`, `PRODUCTION_USER`, and `PRODUCTION_SSH_KEY`.

TLS certificates should be placed in `docker/nginx/ssl` and the Nginx server block can then be extended for HTTPS. Do not commit private keys or production `.env` files.
