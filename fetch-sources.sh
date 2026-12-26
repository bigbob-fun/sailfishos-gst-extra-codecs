#!/bin/bash
# Downloads the five upstream archives into rpm/ and checks them.
set -euo pipefail
cd "$(dirname "$0")/rpm"
for url in \
  https://gstreamer.freedesktop.org/src/gst-libav/gst-libav-1.26.11.tar.xz \
  https://ffmpeg.org/releases/ffmpeg-7.1.6.tar.xz \
  https://downloads.videolan.org/pub/videolan/dav1d/1.5.5/dav1d-1.5.5.tar.xz \
  https://gstreamer.freedesktop.org/src/gst-plugins-bad/gst-plugins-bad-1.26.11.tar.xz
do
  [ -f "${url##*/}" ] || curl -fL --retry 3 -o "${url##*/}" "${url}"
done
[ -f thumbnaild-0.1.3.tar.gz ] || curl -fL --retry 3 -o thumbnaild-0.1.3.tar.gz \
  https://github.com/sailfishos/thumbnaild/archive/refs/tags/0.1.3.tar.gz
sha256sum -c SHA256SUMS
