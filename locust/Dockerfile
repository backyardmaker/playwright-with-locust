# Set build arguments
ARG APP_DIR=/app
ARG PYTHON_DEP_BUILD_PATH=/dockerbuild
ARG GROUP_NAME=locust
ARG USER_NAME=locustuser
ARG GROUP_ID=1001
ARG USER_ID=1001

#===============
# Build Stage
#===============

# Base image
FROM python:3.12-slim as build-base

ARG PYTHON_DEP_BUILD_PATH

# Copy requirements and install as created user
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --no-cache -r requirements.txt --target "${PYTHON_DEP_BUILD_PATH}"

#===============
# Runner Stage
#===============

# Base image
FROM python:3.12-slim

ARG APP_DIR
ARG PYTHON_DEP_BUILD_PATH
ARG GROUP_NAME
ARG USER_NAME
ARG GROUP_ID
ARG USER_ID

ENV PLAYWRIGHT_BROWSERS_PATH=/home/${USER_NAME}

# Create app directory and non-root user
RUN mkdir -p "${APP_DIR}" && \
    groupadd -g ${GROUP_ID} ${GROUP_NAME} && \
    useradd -m -u ${USER_ID} -g ${GROUP_ID} ${USER_NAME}

# Copy source code
COPY locust.py ${APP_DIR}/
COPY src/ ${APP_DIR}/src

# Copy python dependencies
COPY --from=build-base ${PYTHON_DEP_BUILD_PATH} /usr/local/lib/python3.12/
RUN mv /usr/local/lib/python3.12/bin/* /usr/local/bin && \
    # Verify playwright exec correctly configured
    which playwright && \
    # Verify locust exec correctly configured
    which locust

# Install chromium
RUN playwright install --with-deps chromium && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Remove unused system packages
RUN apt-get remove -y --purge \
    apt \
    apt-utils \
    bash \
    dpkg \
    dpkg-deb \
    dpkg-divert \
    dpkg-maintscript-helper \
    dpkg-query \
    dpkg-realpath \
    dpkg-split \
    dpkg-statoverride \
    dpkg-trigger \
    update-alternatives \
    xargs \
    xkbbell \
    xkbcomp \
    xkbevd \
    xkbprint \
    xkbvleds \
    xkbwatch \
    xvfb-run \
    xvfb  || true && \
    apt-get autoremove -y 

# Set working directory
WORKDIR ${APP_DIR}

# Change ownership to non-root user
RUN chown -R ${USER_ID}:${GROUP_ID} ${APP_DIR}

# Expose ports used by locust
EXPOSE 8089 5557 5558

# Switch to non-root user
USER ${USER_ID}:${GROUP_ID}

ENTRYPOINT ["locust", "-f", "locust.py"]