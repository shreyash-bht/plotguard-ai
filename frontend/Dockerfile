FROM node:22-alpine AS deps
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci

FROM node:22-alpine AS build
WORKDIR /app
ENV NEXT_TELEMETRY_DISABLED=1

COPY --from=deps /app/node_modules ./node_modules
COPY . .

# next.config.ts bakes the rewrite target at build time. Inside Compose the
# core API is reachable as http://api:8080, not localhost.
ARG CORE_API_ORIGIN=http://api:8080
ENV CORE_API_ORIGIN=$CORE_API_ORIGIN \
    NEXT_PUBLIC_API_BASE_URL=/api/core

RUN npm run build

FROM node:22-alpine AS runner
WORKDIR /app
ENV NODE_ENV=production \
    NEXT_TELEMETRY_DISABLED=1 \
    CORE_API_ORIGIN=http://api:8080 \
    NEXT_PUBLIC_API_BASE_URL=/api/core

COPY package.json package-lock.json ./
RUN npm ci --omit=dev

COPY --from=build /app/.next ./.next
COPY --from=build /app/next.config.ts ./next.config.ts

EXPOSE 3000
CMD ["npm", "start"]
