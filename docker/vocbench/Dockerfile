FROM eclipse-temurin:21-jre-jammy

WORKDIR /opt/vocbench3

# Supporte à la fois une extraction directe et une extraction dans un sous-dossier semanticturkey-*
COPY distribution/ /tmp/dist/

RUN if [ -d /tmp/dist/semanticturkey-15.2.0 ]; then \
        cp -r /tmp/dist/semanticturkey-15.2.0/* /opt/vocbench3/; \
    elif [ -d /tmp/dist/semanticturkey* ]; then \
        cp -r /tmp/dist/semanticturkey*/* /opt/vocbench3/; \
    else \
        cp -r /tmp/dist/* /opt/vocbench3/; \
    fi \
    && rm -rf /tmp/dist \
    && test -f /opt/vocbench3/bin/semanticturkey.sh \
    && chmod +x /opt/vocbench3/bin/semanticturkey.sh \
    && mkdir -p /opt/vocbench3/data

EXPOSE 1979
CMD ["/opt/vocbench3/bin/semanticturkey.sh"]
