#!/usr/bin/env bash
# Concatenate the chapters into BOOK.md, and build FOREGROUND.epub if pandoc is installed.
set -euo pipefail
cd "$(dirname "$0")/.."
: > BOOK.md
for f in book/*.md; do
  sed -e 's#\.\./docs/#docs/#g' -e 's#\.\./\.claude/#.claude/#g' -e 's#\.\./tools/#tools/#g' "$f" >> BOOK.md
  printf '\n\n' >> BOOK.md
done
echo "wrote BOOK.md ($(wc -w < BOOK.md) words)"
if command -v pandoc >/dev/null; then
  pandoc BOOK.md -o FOREGROUND.epub --metadata title="FOREGROUND: The Design Law of the Near Layer" \
    --metadata author="Lewis James Seals Jr." --metadata author="Chris Johnson" --metadata lang=en \
    --epub-cover-image=docs/cover/foreground-cover.png --toc --toc-depth=2 --split-level=1 --resource-path=. 2>/dev/null && echo "wrote FOREGROUND.epub"
fi
