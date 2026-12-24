# syntax=docker/dockerfile:1.7
# huskron.com – Easypanel build. Designed to stay well under 1 GB of memory during build and run.

# Stage 1: product photos from kadmec.com, matched by product code and converted to WebP.
# Photos are kept in a BuildKit cache between deploys, so only new or missing photos are downloaded.
# The step is time-limited (PHOTO_TIME_LIMIT, seconds) and never fails the build.
FROM python:3.12-slim AS photos
ENV PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_ROOT_USER_ACTION=ignore PYTHONDONTWRITEBYTECODE=1 \
    PHOTO_THREADS=3 PHOTO_TIME_LIMIT=900
RUN --mount=type=cache,target=/root/.cache/pip pip install pillow
WORKDIR /w
COPY deploy/img/ ./
RUN --mount=type=cache,id=huskron-photos,target=/cache \
    mkdir -p /cache/products /w/products ; \
    timeout -s KILL 1200 python3 fetch_images.py --out /cache/products ; \
    cp -a /cache/products/. /w/products/ ; \
    find /w/products -name '*.part' -delete ; \
    (cp /cache/_report.txt /w/_report.txt 2>/dev/null || echo "no photo report" > /w/_report.txt) ; \
    test -d /w/products

# Stage 2: web server (Node, no build step; ~60 MB RAM at runtime)
FROM node:22-alpine
WORKDIR /app
ENV NODE_ENV=production PORT=3000 NODE_OPTIONS=--max-old-space-size=256 \
    NPM_CONFIG_UPDATE_NOTIFIER=false NPM_CONFIG_FUND=false NPM_CONFIG_AUDIT=false
COPY package.json ./
RUN npm install --omit=dev
COPY server.js tr-ip.txt ./
# pre-deploy checks: server code parses and the site is complete
RUN node --check server.js
COPY site ./site
RUN test -f site/index.html && test -f site/sitemap.xml && test -f site/robots.txt \
    && [ "$(find site -name index.html | wc -l)" -gt 2000 ]
COPY --from=photos /w/products ./site/images/products
COPY --from=photos /w/_report.txt ./photo-report.txt
USER node
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s CMD wget -qO- http://127.0.0.1:3000/healthz || exit 1
CMD ["node", "server.js"]
