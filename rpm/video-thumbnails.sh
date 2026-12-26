#!/bin/sh
# Puts the video thumbnail tool of this package in the place of the Sailfish OS
# one, whose path is fixed in the thumbnail library, or gives the original back.
# Usage: video-thumbnails.sh enable|disable|status      (root, also run by the RPM)
TOOL=/usr/bin/thumbnaild-video
DIR=/usr/libexec/gst-extra-codecs
NEW="$DIR/thumbnaild-video"
ORIGINAL="$DIR/thumbnaild-video.original"
STATE="$DIR/installed.md5"

sum() { md5sum < "$1" | cut -d' ' -f1; }
ours() { [ -s "$STATE" ] && [ -f "$TOOL" ] && [ "$(sum "$TOOL")" = "$(cat "$STATE")" ]; }

put() { # file: copied next to the tool, checked, then renamed over it
    cp -p "$1" "$TOOL.new" && [ "$(sum "$1")" = "$(sum "$TOOL.new")" ] &&
        chown root:root "$TOOL.new" && chmod 755 "$TOOL.new" && mv -f "$TOOL.new" "$TOOL" && return 0
    rm -f "$TOOL.new"
    return 1
}

case "$1" in
enable)
    [ -f "$TOOL" ] && [ -f "$NEW" ] || exit 0
    # Anything that is not ours is the system tool, possibly just updated
    if ! ours; then
        cp -p "$TOOL" "$ORIGINAL.new" && [ "$(sum "$TOOL")" = "$(sum "$ORIGINAL.new")" ] &&
            mv -f "$ORIGINAL.new" "$ORIGINAL" || { rm -f "$ORIGINAL.new"; echo "video thumbnails: no backup, nothing replaced" >&2; exit 0; }
    fi
    put "$NEW" && sum "$NEW" > "$STATE" || { echo "video thumbnails: not replaced" >&2; exit 0; }
    # A failed thumbnail is remembered as an empty file and never tried again
    find /home/*/.cache/org.nemomobile/thumbnails -type f -size 0 -delete 2>/dev/null
    ;;
disable)
    # If the system tool came back by itself, it is left alone
    if ours && [ -f "$ORIGINAL" ]; then put "$ORIGINAL" || { echo "video thumbnails: original not restored, package kept" >&2; exit 1; }; fi
    rm -f "$ORIGINAL" "$STATE"
    ;;
status)
    ours && echo "video thumbnails: gst-extra-codecs" || echo "video thumbnails: Sailfish OS"
    ;;
*)
    echo "Usage: $0 enable|disable|status"; exit 1
    ;;
esac
exit 0
