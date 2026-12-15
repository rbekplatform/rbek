# syntax=docker/dockerfile:1
FROM python:3.12-slim-bookworm AS base

RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends \
      bash ca-certificates coreutils curl tar util-linux; \
    rm -rf /var/lib/apt/lists/*; \
    python3.12 -c 'import sys; assert sys.version_info[:2] == (3, 12)'; \
    test "$(uname -m)" = x86_64

FROM base AS release

RUN set -eux; \
    base="https://releases.rbekplatform.com/cli/stable/versions/0.2.2"; \
    dir="/release/stable/versions/0.2.2"; \
    mkdir -p "$dir"; \
    for file in install.sh rbek-cli-0.2.2.tar.gz rbek-cli-0.2.2.tar.gz.sha256; do \
      curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --max-time 90 "$base/$file" -o "$dir/$file"; \
    done; \
    cd "$dir"; \
    printf '%s  %s\n' \
      99b6e9fb4a6032ed8e280690eae13948ded10c97957ee91221f23af9d4746b92 install.sh \
      29ac5919b796bd06639aa9b3e8ef777806ae5c580a06f3043f253c26f0c8786a rbek-cli-0.2.2.tar.gz | sha256sum -c -; \
    test "$(cat rbek-cli-0.2.2.tar.gz.sha256)" = "29ac5919b796bd06639aa9b3e8ef777806ae5c580a06f3043f253c26f0c8786a  rbek-cli-0.2.2.tar.gz"; \
    chmod 0755 /release /release/stable /release/stable/versions "$dir"; \
    chmod 0644 "$dir/"*

FROM base AS runtime

LABEL org.opencontainers.image.title="RBEK" \
      org.opencontainers.image.description="RBEK governed execution runtime" \
      org.opencontainers.image.version="0.2.2" \
      org.opencontainers.image.source="https://github.com/rbekplatform/rbek" \
      org.opencontainers.image.url="https://rbekplatform.com" \
      org.opencontainers.image.vendor="RBEK Platform"

RUN groupadd --gid 10001 rbek && \
    useradd --uid 10001 --gid 10001 --create-home --shell /bin/bash rbek && \
    install -d -o rbek -g rbek /workspace

ENV HOME=/home/rbek
ENV PATH="/home/rbek/.local/bin:${PATH}"
WORKDIR /workspace
USER 10001:10001

# Install only from the verified local mirror, without network access.
# The installer and archive are mounted only for this build step.
RUN --network=none --mount=type=bind,from=release,source=/release,target=/release,ro \
    set -eux; \
    RBEK_VERSION=0.2.2 RBEK_CHANNEL=stable RBEK_RELEASE_BASE=/release \
      RBEK_PYTHON=/usr/local/bin/python3.12 \
      RBEK_INSTALL_PREFIX=/home/rbek/.local/share/rbek-cli \
      RBEK_BIN_DIR=/home/rbek/.local/bin \
      bash /release/stable/versions/0.2.2/install.sh; \
    test "$(rbek-cli --version)" = "RBEK 0.2.2"; \
    cd /home/rbek/.local/share/rbek-cli/0.2.2/legal; \
    sha256sum --strict -c SHA256SUMS --quiet; \
    test -f THIRD_PARTY_NOTICES.txt

ENTRYPOINT ["rbek-cli"]
CMD ["--version"]

# Editor tooling is separate from the minimal runtime image.
FROM runtime AS developer
USER root
RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends git openssh-client procps; \
    rm -rf /var/lib/apt/lists/*
USER rbek
ENTRYPOINT []
CMD ["/bin/bash"]

# Keep the normal Docker build on the previously certified runtime target.
FROM runtime AS cli
