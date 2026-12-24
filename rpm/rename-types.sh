#!/bin/sh
# Gives the elements and types of this plugin their own names, so that it can be
# installed next to a complete gst-libav. Usage: rename-types.sh FILES...
sed -i -e 's/GstFFMpegVidDec/GstFFMpegXVidDec/g' -e 's/GstFFMpegAudDec/GstFFMpegXAudDec/g' \
  -e 's/"GstLibAVVidDec/"GstLibAVXVidDec/g' -e 's/"avdec_%s"/"avxdec_%s"/g' "$@"
