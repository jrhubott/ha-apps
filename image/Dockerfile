# The Music Assistant server image built from the fork's source (the "server" context is the
# server's own Dockerfile), with the fork's frontend wheel in place of the pinned one. The plugins
# come from the private community catalog, or are built in (the "plugin" context is their
# repository) for a channel that has not moved to the catalog yet.
# A source build has no bundled service credentials: the user's own come from
# MASS_APP_VARS_FILE, on the Home Assistant share mapped read-only into the app.
FROM server

COPY music_assistant_frontend-*.whl install_frontend.py /tmp/frontend/
RUN python /tmp/frontend/install_frontend.py /tmp/frontend \
    && rm -rf /tmp/frontend \
    && rm -f /app/build_info.json

# Either way the build fails when this server is not as expected: a plugin that does not suit it or
# is already in it, or a catalog address that is not where it was.
ARG CATALOG_URL
ARG CATALOG_PLUGINS
RUN --mount=type=bind,from=plugin,target=/tmp/plugin \
    --mount=type=bind,source=use_catalog.py,target=/tmp/use_catalog.py \
    if [ -n "$CATALOG_URL" ]; then \
        python /tmp/use_catalog.py "$CATALOG_URL" $CATALOG_PLUGINS; \
    else \
        python /tmp/plugin/scripts/install.py; \
    fi

ENV MASS_APP_VARS_FILE=/share/music_assistant_dev/app_vars.json

ARG APP_VERSION
ARG APP_NAME
ARG APP_SUMMARY
ARG MASS_VERSION
ARG CHANNEL
ARG SERVER_REF
ARG FRONTEND_REF
ARG PLUGIN_REF
ARG SOURCE_URL
LABEL \
    org.opencontainers.image.title="${APP_NAME}" \
    org.opencontainers.image.description="Music Assistant server ${MASS_VERSION}: ${APP_SUMMARY}. Unofficial build without the bundled service credentials." \
    org.opencontainers.image.source="${SOURCE_URL}" \
    org.opencontainers.image.version="${APP_VERSION}" \
    org.opencontainers.image.authors="jrhubott" \
    io.hass.version="${APP_VERSION}" \
    io.hass.name="${APP_NAME}" \
    io.hass.description="${APP_SUMMARY}" \
    io.github.ha-apps.channel="${CHANNEL}" \
    io.github.ha-apps.server-ref="${SERVER_REF}" \
    io.github.ha-apps.frontend-ref="${FRONTEND_REF}" \
    io.github.ha-apps.plugin-ref="${PLUGIN_REF}"
