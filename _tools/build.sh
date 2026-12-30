#!/bin/sh
# Gera o site inteiro. Uso: sh _tools/build.sh
cd "$(dirname "$0")" && for f in build_internas build_paginas footer_fab seo seo_static; do python3 $f.py || exit 1; done
for f in ../index.html ../conversa.html ../triade-de-valor.html ../tese.html ../cases/*.html ../comunidade/index.html ../talentos/index.html ../servicos/posicionamento-de-marca.html ../servicos/gestao-de-marca.html ../servicos/direcao-criativa.html ../servicos/consultoria-de-marketing.html; do grep -q 'id="menu"' "$f" || { echo "ERRO: $f saiu sem o menu atual"; exit 1; }; done
