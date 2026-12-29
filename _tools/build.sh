#!/bin/sh
# Gera o site inteiro. Uso: sh _tools/build.sh
cd "$(dirname "$0")" && for f in build_internas build_paginas footer_fab seo seo_static; do python3 $f.py || exit 1; done
