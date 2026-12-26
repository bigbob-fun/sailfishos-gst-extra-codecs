%global gst_version 1.26.11
%global ffmpeg_version 7.1.6
%global dav1d_version 1.5.5
%global thumbnaild_version 0.1.3
# The static libraries are linked in without debug sources
%global debug_package %{nil}

Name:       gst-extra-codecs
Summary:    4K, AV1, E-AC3, DTS, TrueHD, MS-MPEG4 and picture subtitles for Sailfish OS
Version:    1.1.0
Release:    1.bigbob.fun
License:    LGPL-2.1-or-later AND LGPL-2.0-or-later AND BSD-2-Clause AND BSD-3-Clause
URL:        https://github.com/bigbob-fun/sailfishos-gst-extra-codecs
Source0:    https://gstreamer.freedesktop.org/src/gst-libav/gst-libav-%{gst_version}.tar.xz
Source1:    https://ffmpeg.org/releases/ffmpeg-%{ffmpeg_version}.tar.xz
Source2:    https://downloads.videolan.org/pub/videolan/dav1d/%{dav1d_version}/dav1d-%{dav1d_version}.tar.xz
Source3:    https://gstreamer.freedesktop.org/src/gst-plugins-bad/gst-plugins-bad-%{gst_version}.tar.xz
Source4:    https://github.com/sailfishos/thumbnaild/archive/refs/tags/%{thumbnaild_version}.tar.gz#/thumbnaild-%{thumbnaild_version}.tar.gz
Source10:   config.h
Source11:   sinkpool.c
Source12:   sinkpool.h
Source13:   rename-types.sh
Source14:   video-thumbnails.sh
Patch0:     0001-gst-libav-keep-only-the-missing-decoders.patch
Patch1:     0002-dvdspu-silent-property-and-sink-pool.patch
BuildRequires: meson
BuildRequires: ninja
BuildRequires: pkgconfig(gstreamer-1.0)
BuildRequires: pkgconfig(gstreamer-audio-1.0)
BuildRequires: pkgconfig(gstreamer-pbutils-1.0)
BuildRequires: pkgconfig(gstreamer-video-1.0)
BuildRequires: pkgconfig(Qt5Core)
BuildRequires: pkgconfig(Qt5Gui)
BuildRequires: pkgconfig(zlib)
Requires:   gstreamer1.0 >= 1.26
Requires:   gstreamer1.0-plugins-base

%description
Adds the formats Sailfish OS does not play out of the box to every application
based on GStreamer, such as Gallery and Lautta:
- video: AV1, MS-MPEG4 (old DivX), and the H.264, HEVC and VP9 that the video
  chip refuses (4K, 4:2:2, 4:4:4, 12 bits)
- audio: E-AC3 (Dolby Digital Plus), DTS, TrueHD
- picture subtitles: Blu-ray (PGS) and DVD (VobSub)
- video thumbnails: HEVC and AV1
Software decoding only. One system file is replaced, the video thumbnail tool
/usr/bin/thumbnaild-video; removing the package puts it back.

%prep
%setup -q -c -T -a 0 -a 1 -a 2 -a 3 -a 4
cd gst-libav-%{gst_version}
sh %{SOURCE13} ext/libav/gstav*.[ch]
patch -p1 < %{PATCH0}
cp %{SOURCE10} %{SOURCE11} %{SOURCE12} ext/libav/
cd ../gst-plugins-bad-%{gst_version}
patch -p1 < %{PATCH1}
cp %{SOURCE11} %{SOURCE12} gst/dvdspu/

%build
top="$PWD"

# 1. dav1d, static
meson setup build-dav1d dav1d-%{dav1d_version} --buildtype=release \
    --prefix="$top/deps" --libdir=lib -Ddefault_library=static -Db_staticpic=true \
    -Denable_tests=false -Denable_tools=false
ninja -C build-dav1d install

# 2. FFmpeg, static, LGPL, only the decoders of the plugin
export PKG_CONFIG_PATH="$top/deps/lib/pkgconfig"
mkdir -p build-ffmpeg && cd build-ffmpeg
../ffmpeg-%{ffmpeg_version}/configure --prefix=/usr --libdir=/usr/lib \
    --enable-static --disable-shared --enable-pic \
    --disable-everything --disable-autodetect --disable-programs --disable-doc \
    --disable-network --disable-debug --disable-avdevice --disable-avfilter \
    --disable-swscale --disable-swresample --enable-libdav1d \
    --enable-decoder=libdav1d,eac3,dca,truehd,mlp,msmpeg4v1,msmpeg4v2,msmpeg4v3,h264,hevc,vp9
make %{?_smp_mflags}
make install DESTDIR="$top/ffmpeg-root"
cd "$top"

# 3. The decoders plugin
src=gst-libav-%{gst_version}/ext/libav
gst="gstreamer-1.0 gstreamer-base-1.0 gstreamer-video-1.0 gstreamer-audio-1.0 gstreamer-pbutils-1.0"
gcc -shared -fPIC -O2 -DHAVE_CONFIG_H -Wall -Wno-deprecated-declarations -Wno-unused \
    -I$src -Iffmpeg-root/usr/include $(pkg-config --cflags $gst) \
    $src/gstav.c $src/gstavauddec.c $src/gstavviddec.c $src/gstavutils.c \
    $src/gstavcodecmap.c $src/sinkpool.c -o libgstlibavextra.so \
    -Wl,-Bsymbolic -Wl,--exclude-libs,ALL -Wl,-z,defs -Wl,--as-needed \
    -Lffmpeg-root/usr/lib -Ldeps/lib -lavcodec -lavutil -ldav1d \
    $(pkg-config --libs $gst) -lm -lpthread -ldl

# 4. The picture subtitles plugin
src=gst-plugins-bad-%{gst_version}/gst/dvdspu
gst="gstreamer-1.0 gstreamer-base-1.0 gstreamer-video-1.0"
gcc -shared -fPIC -O2 -Wall -DGETTEXT_PACKAGE='"gst-plugins-bad-1.0"' \
    -DVERSION='"%{gst_version}"' -DPACKAGE='"gst-plugins-bad"' -DGST_LICENSE='"LGPL"' \
    -DGST_PACKAGE_NAME='"%{name} for Sailfish OS"' -DGST_PACKAGE_ORIGIN='"%{url}"' \
    -I$src $(pkg-config --cflags $gst) $src/*.c -o libgstdvdspu.so \
    -Wl,-z,defs -Wl,--as-needed $(pkg-config --libs $gst) -lm

# 5. A second static FFmpeg, with every decoder, and the video thumbnail tool of
#    Sailfish OS built on it, source unchanged
mkdir -p build-ffmpeg-full && cd build-ffmpeg-full
../ffmpeg-%{ffmpeg_version}/configure --prefix=/usr --libdir=/usr/lib \
    --enable-static --disable-shared --enable-pic --disable-autodetect \
    --disable-programs --disable-doc --disable-network --disable-debug \
    --disable-avdevice --disable-avfilter --disable-swresample --disable-encoders \
    --disable-muxers --disable-hwaccels --disable-protocols --enable-protocol=file \
    --enable-libdav1d --enable-zlib
make %{?_smp_mflags}
make install DESTDIR="$top/ffmpeg-full-root"
cd "$top"
src=thumbnaild-%{thumbnaild_version}/tools
g++ -std=c++11 -O2 -fPIE -pie -Wall -I$src -Iffmpeg-full-root/usr/include \
    $(pkg-config --cflags Qt5Core Qt5Gui) $src/thumbnaild-video/*.cpp -o thumbnaild-video \
    -Wl,--as-needed -Lffmpeg-full-root/usr/lib -Ldeps/lib \
    -lavformat -lavcodec -lswscale -lavutil -ldav1d \
    $(pkg-config --libs Qt5Core Qt5Gui) -lz -lm -lpthread -ldl

%install
for f in libgstlibavextra.so libgstdvdspu.so; do
    install -D -m 755 $f %{buildroot}%{_libdir}/gstreamer-1.0/$f
    strip -g %{buildroot}%{_libdir}/gstreamer-1.0/$f
done
install -D -m 755 thumbnaild-video %{buildroot}%{_libexecdir}/%{name}/thumbnaild-video
strip %{buildroot}%{_libexecdir}/%{name}/thumbnaild-video
install -m 755 %{SOURCE14} %{buildroot}%{_libexecdir}/%{name}/
lic=%{buildroot}%{_datadir}/licenses/%{name}
install -D -m 644 ffmpeg-%{ffmpeg_version}/COPYING.LGPLv2.1 $lic/COPYING.LGPLv2.1
install -D -m 644 gst-plugins-bad-%{gst_version}/COPYING $lic/COPYING.gst-plugins-bad
install -D -m 644 dav1d-%{dav1d_version}/COPYING $lic/COPYING.dav1d
install -D -m 644 thumbnaild-%{thumbnaild_version}/LICENSE.BSD $lic/LICENSE.thumbnaild

%post
%{_libexecdir}/%{name}/video-thumbnails.sh enable

# An update of thumbnaild brings the system tool back: take its place again
%triggerin -- thumbnaild
%{_libexecdir}/%{name}/video-thumbnails.sh enable

%preun
[ "$1" -gt 0 ] || %{_libexecdir}/%{name}/video-thumbnails.sh disable

%files
%{_libdir}/gstreamer-1.0/libgstlibavextra.so
%{_libdir}/gstreamer-1.0/libgstdvdspu.so
%dir %{_libexecdir}/%{name}
%{_libexecdir}/%{name}/thumbnaild-video
%{_libexecdir}/%{name}/video-thumbnails.sh
%ghost %attr(0755,root,root) %{_libexecdir}/%{name}/thumbnaild-video.original
%ghost %attr(0644,root,root) %{_libexecdir}/%{name}/installed.md5
%{_datadir}/licenses/%{name}

%changelog
* Sat Dec 26 2026 Stéphane COLIN <bigbob.fun@gmail.com> 1.1.0-1.bigbob.fun
- H.264, HEVC and VP9 that the video chip refuses are decoded in software: 4K,
  4:2:2, 4:4:4, greyscale, 12 bits
- Video thumbnails for HEVC and AV1

* Thu Dec 24 2026 Stéphane COLIN <bigbob.fun@gmail.com> 1.0.2-1.bigbob.fun
- First public release, built from the upstream archives
