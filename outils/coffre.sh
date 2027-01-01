#!/bin/bash
# Chiffre le dossier prive/ (Gribi, textes, programmes, accès Zapier) dans prive.tar.gz.gpg avec la clé GRIBI_KEY.
# Usage : GRIBI_KEY=... bash outils/coffre.sh
set -e; cd "$(dirname "$0")/.."
tar czf - --exclude='__pycache__' prive | gpg --batch --yes --symmetric --cipher-algo AES256 --passphrase "$GRIBI_KEY" -o prive.tar.gz.gpg
ls -l prive.tar.gz.gpg
