# -*- coding: utf-8 -*-
__author__ = "Paul Schifferer <dm@sweetrpg.com>"
"""constants.py
Constants for keys and environment variable names
"""

AUTH0_CLIENT_ID = "AUTH0_CLIENT_ID"
AUTH0_CLIENT_SECRET = "AUTH0_CLIENT_SECRET"
AUTH0_CALLBACK_URL = "AUTH0_CALLBACK_URL"
AUTH0_DOMAIN = "AUTH0_DOMAIN"
AUTH0_AUDIENCE = "AUTH0_AUDIENCE"
AUTH0_LOGIN_URL = "AUTH0_LOGIN_URL"

KANKA_CLIENT_ID = "KANKA_CLIENT_ID"
KANKA_CLIENT_SECRET = "KANKA_CLIENT_SECRET"
KANKA_CALLBACK_URL = "KANKA_CALLBACK_URL"
KANKA_DOMAIN = "KANKA_DOMAIN"
KANKA_AUDIENCE = "KANKA_AUDIENCE"

SENTRY_DSN = "SENTRY_DSN"
SENTRY_ENV = "SENTRY_ENV"

APPLICATION_NAME = "sweetrpg-assets-web"

# session keys
JWT_PAYLOAD = "jwt_payload"
CURRENT_USER_ID = "current_user_id"

# global keys
SWEETRPG_API_CLIENT_KEY = "sweetrpg-api-client"

# Configuration
SEGMENT_WRITE_KEY = "SEGMENT_WRITE_KEY"
DEBUG = "DEBUG"
PORT = "PORT"
LOG_LEVEL = "LOG_LEVEL"
DB_HOST = "DB_HOST"
DB_PORT = "DB_PORT"
DB_USER = "DB_USER"
DB_PW = "DB_PW"
DB_NAME = "DB_NAME"
DB_OPTS = "DB_OPTS"
REDIS_HOST = "REDIS_HOST"
REDIS_PORT = "REDIS_PORT"
REDIS_DB = "REDIS_DB"
REDIS_PASS = "REDIS_PASS"
LOGSTASH_HOST = "LOGSTASH_HOST"
LOGSTASH_DB_PATH = "LOGSTASH_DB_PATH"
LOGSTASH_TRANSPORT = "LOGSTASH_TRANSPORT"
LOGSTASH_PORT = "LOGSTASH_PORT"

SHELF_API_BASE_URL = "SHELF_API_BASE_URL"

# Shared suite-wide login session (see shared_session.py) - auth-web's own dedicated Redis
# instance, distinct from this app's cache Redis above.
SHARED_SESSION_REDIS_HOST = "SHARED_SESSION_REDIS_HOST"
SHARED_SESSION_REDIS_PORT = "SHARED_SESSION_REDIS_PORT"
SHARED_SESSION_REDIS_DB = "SHARED_SESSION_REDIS_DB"
SHARED_SESSION_REDIS_PASS = "SHARED_SESSION_REDIS_PASS"

# Cross-namespace edit-session store (sweetrpg-catalog's Redis, REDIS_DB=2) - see
# docs/frontend-conventions.md's "Edit session schema" in sweetrpg/platform. Read-only here:
# this app only checks whether a staged asset is still owned by a live session, never writes.
EDIT_SESSION_REDIS_HOST = "EDIT_SESSION_REDIS_HOST"
EDIT_SESSION_REDIS_PORT = "EDIT_SESSION_REDIS_PORT"
EDIT_SESSION_REDIS_DB = "EDIT_SESSION_REDIS_DB"
EDIT_SESSION_REDIS_PASS = "EDIT_SESSION_REDIS_PASS"

# catalog-api base URL, used by the staged-asset reclaim job to check whether a pending
# submission still references a staged cover/sample before deleting it.
CATALOG_API_URL = "CATALOG_API_URL"

# Shared secret the reclaim CronJob presents via the X-Reclaim-Token header - the job runs
# unauthenticated-session (no user), so it can't use the normal X-Forwarded-User check.
RECLAIM_JOB_TOKEN = "RECLAIM_JOB_TOKEN"
# Prefix this app is mounted under behind the reverse proxy (e.g. "/assets") - Traefik strips it
# before the request reaches this pod, so it must be re-added to every url_for()-generated link.
# See PrefixMiddleware in main.py. Previously unused (always ""); now consumed there.
APPLICATION_BASE_PATH = "APPLICATION_BASE_PATH"

# Suite-wide platform root (see docs/frontend-conventions.md in sweetrpg/platform)
ROOT_URL = "ROOT_URL"

# shared-web base URL, serving the platform's shared branding (logo, favicon, stylesheet) -
# see docs/frontend-conventions.md in sweetrpg/platform
SHARED_URL = "SHARED_URL"

# auth-api answers which roles a caller holds (see permissions.py).
AUTH_API_URL = "AUTH_API_URL"
AUTHZ_SERVICE_NAME = "assets-web"

# admin-api integration (banners, maintenance mode)
ADMIN_API_URL = "ADMIN_API_URL"
MAINTENANCE_MODE_SCOPES = ["platform", "service:assets"]

# Path to the build-info.json the Docker build writes (see Dockerfile) - already present as a
# configmap key, previously unused by any code.
BUILD_INFO_PATH = "BUILD_INFO_PATH"

# Asset storage
ASSET_DATA_PATH = "ASSET_DATA_PATH"
ASSET_CACHE_TTL = "ASSET_CACHE_TTL"
ALLOWED_KINDS = frozenset(
    {
        "avatar",
        "map",
        "token",
        "portrait",
        "cover",
        "cover-staged",
        "sample",
        "sample-staged",
    }
)
MAX_ASSET_UPLOAD_BYTES = 5 * 1024 * 1024
ALLOWED_CONTENT_TYPES = frozenset({"image/png", "image/jpeg", "image/webp"})
# Uploads are stored as `image.<ext>` - some clients send parts with no extension in the
# filename, so the storage extension comes from the (validated) content type.
CONTENT_TYPE_EXTENSIONS = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/webp": ".webp",
}

STAGED_MAX_FILES = "STAGED_MAX_FILES"
STAGED_MAX_BYTES = "STAGED_MAX_BYTES"

# Rate limiting
RATE_LIMIT = "RATE_LIMIT"

# Tracing
OTEL_EXPORTER_OTLP_ENDPOINT = "OTEL_EXPORTER_OTLP_ENDPOINT"
