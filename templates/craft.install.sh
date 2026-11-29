#!/bin/sh
set -eu

root=${1:-/data}
release="$APP-web-$VERSION"
destination="$root/releases/$release-$SHA256"

if [ ! -f "$destination/index.html" ]; then
    work=$(mktemp -d "$root/.install.XXXXXXXX")
    trap 'rm -rf "$work"' EXIT
    wget -q -O "$work/release.zip" "https://github.com/storytold/$APP/releases/download/v$VERSION/$release.zip"
    echo "$SHA256  $work/release.zip" | sha256sum -c -
    unzip -q "$work/release.zip" -d "$work"
    test -f "$work/$release/index.html"
    mkdir -p "$root/releases"
    mv "$work/$release" "$destination"
fi

ln -sfn "releases/$release-$SHA256" "$root/$APP"
