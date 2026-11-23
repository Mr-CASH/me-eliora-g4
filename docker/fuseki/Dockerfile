FROM eclipse-temurin:21-jre-jammy

ARG FUSEKI_VERSION=6.2.0
ARG FUSEKI_ARCHIVE="apache-jena-fuseki-${FUSEKI_VERSION}.tar.gz"

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl tar \
    && rm -rf /var/lib/apt/lists/* \
    && mkdir -p /opt /fuseki/databases

RUN (curl -fsSL "https://dlcdn.apache.org/jena/binaries/${FUSEKI_ARCHIVE}" -o /tmp/fuseki.tar.gz || \
     curl -fsSL "https://archive.apache.org/dist/jena/binaries/${FUSEKI_ARCHIVE}" -o /tmp/fuseki.tar.gz) \
    && tar -xzf /tmp/fuseki.tar.gz -C /opt \
    && mv "/opt/apache-jena-fuseki-${FUSEKI_VERSION}" /opt/fuseki \
    && rm -f /tmp/fuseki.tar.gz \
    && chmod +x /opt/fuseki/fuseki-server

ENV FUSEKI_HOME=/opt/fuseki \
    FUSEKI_BASE=/fuseki

COPY entrypoint.sh /opt/fuseki/entrypoint.sh
RUN chmod +x /opt/fuseki/entrypoint.sh

EXPOSE 3030

ENTRYPOINT ["/opt/fuseki/entrypoint.sh"]
CMD ["--tdb2", "--update", "--loc=/fuseki/databases/eliora", "/eliora"]
