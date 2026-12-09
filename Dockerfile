# Stage 1: product photos from kadmec.com, matched by product code and converted to WebP.
# Docker reuses this layer until the photo list changes, so photos are not downloaded on every deploy.
FROM python:3.12-slim AS photos
RUN pip install --no-cache-dir pillow
WORKDIR /w
COPY deploy/img/ ./
RUN python3 fetch_images.py --out /w/products

# Stage 2: web server
FROM node:22-alpine
WORKDIR /app
ENV NODE_ENV=production PORT=3000
COPY package.json ./
RUN npm install --omit=dev --no-audit --no-fund
COPY server.js ./
COPY site ./site
COPY --from=photos /w/products ./site/images/products
COPY --from=photos /w/_report.txt ./photo-report.txt
USER node
EXPOSE 3000
HEALTHCHECK --interval=30s --timeout=5s CMD wget -qO- http://127.0.0.1:3000/healthz || exit 1
CMD ["node", "server.js"]
