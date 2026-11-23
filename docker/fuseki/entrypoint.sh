#!/bin/sh
set -e

# S'assurer que le répertoire de la base TDB2 existe dans le volume monté
mkdir -p /fuseki/databases/eliora

exec /opt/fuseki/fuseki-server "$@"

