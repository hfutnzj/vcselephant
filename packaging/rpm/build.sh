#!/usr/bin/env bash
# Build a vcselephant RPM from the working tree: ./packaging/rpm/build.sh
set -euo pipefail

root="$(cd "$(dirname "$0")/../.." && pwd)"
version="$(sed -n 's/^version = "\(.*\)"/\1/p' "$root/client/Cargo.toml" | head -n 1)"
topdir="${TOPDIR:-$root/target/rpm}"

mkdir -p "$topdir"/{BUILD,BUILDROOT,RPMS,SOURCES,SPECS,SRPMS}

# Source tarball with the prefix rpmbuild expects.
tar -C "$root" \
    --exclude=.git --exclude=target --exclude=.github \
    --transform "s,^\.,vcselephant-$version," \
    -czf "$topdir/SOURCES/vcselephant-$version.tar.gz" .

cp "$root/packaging/linux/vcselephant.desktop" "$topdir/SOURCES/"
convert "$root/docs/design/vcselephant-logo.png" -resize 512x512 "$topdir/SOURCES/vcselephant.png"

rpmbuild -bb \
    --define "_topdir $topdir" \
    "$root/packaging/rpm/vcselephant.spec"

find "$topdir/RPMS" -name "vcselephant-$version-*.rpm" -print
