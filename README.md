# gst-extra-codecs: more video, audio and subtitle formats for Sailfish OS

Some of my films had no picture, no sound or no subtitles on the Jolla Phone (2026): Sailfish OS has no decoder for AV1, E-AC3, DTS or TrueHD, and cannot draw the picture subtitles of Blu-rays and DVDs.

**gst-extra-codecs** is one RPM that adds them to GStreamer, so the applications that play through it get them without being changed. I use it with the stock **Gallery** for files on the phone and with [Lautta](https://github.com/muhnschein/lautta) for films on a network share.

<p align="center">
  <img src="screenshots/video-controls/name-size-resolution.jpeg" width="85%" alt="A film with subtitles in the Gallery of the Jolla Phone; its name, size and resolution are at the top left">
</p>

## What plays

✅ = played by me on the phone with this package · 🔧 = decoded without error on the phone from the command line, not watched · ❌ = not supported

### Video

| Format | Stock Sailfish OS | With the package | Local file (Gallery) | Network, SMB (Lautta) |
|---|---|---|---|---|
| **AV1** | ❌ | **added**, software | ✅ | ✅ |
| **MS-MPEG4 v1/v2/v3** (old DivX 3) | ❌ | **added**, software | ✅ v3, 🔧 v1 and v2 | ✅ v2 and v3 |
| H.264 | hardware | unchanged | ✅ | ✅ |
| H.265 / HEVC, 10-bit included | hardware | unchanged | ✅ | ✅ |
| VP9 | hardware | unchanged | 🔧 software decoder only | ✅ |
| MPEG-4 (DivX 4/5, Xvid), MPEG-1/2, VP8, Theora, H.263 | software | unchanged | 🔧 | ✅ |
| WMV / VC-1 | ❌ | ❌ | ❌ | ❌ |

### Audio

| Format | Stock Sailfish OS | With the package | Local file (Gallery) | Network, SMB (Lautta) |
|---|---|---|---|---|
| **E-AC3** (Dolby Digital Plus) | ❌ | **added** | ✅ | ✅ |
| **DTS** | ❌ | **added** | ✅ | ✅ |
| **TrueHD** | ❌ | **added** | ✅ | ✅ |
| AC3 (Dolby Digital) | yes | unchanged | ✅ | ✅ |
| AAC | yes | unchanged | ✅ | ✅ |
| Opus | yes | unchanged | ✅ | ✅ |
| MP3 | yes | unchanged | ✅ | ✅ |
| MP2, FLAC, ALAC (in MP4, not in MKV), Vorbis, Speex | yes | unchanged | 🔧 | ✅ |
| WMA | ❌ | ❌ | ❌ | ❌ |

### Subtitles inside the file

| Format | Stock Sailfish OS | With the package | Local file (Gallery) | Network, SMB (Lautta) |
|---|---|---|---|---|
| **PGS** (Blu-ray, pictures) | ❌ | **added** | ✅ | ✅ |
| **VobSub** (DVD, pictures) | ❌ | **added** | ✅ | ✅ |
| SRT (text) | decoder present, display off (*) | unchanged | ✅ | ✅ |
| ASS/SSA (text, without its styling) | decoder present, display off (*) | unchanged | ✅ | ✅ |
| WebVTT inside an MKV (text) | ❌ | ❌ | ❌ | ❌ |
| DVB (broadcast TV, pictures) | ❌ | ❌ | ❌ | ❌ |

(*) **Subtitles, text or picture, only show after a one-line setting**, because Jolla turns them off in the player. It is explained in [this topic](https://forum.sailfishos.org/t/37199), and in short:

```
devel-su
echo 'QT_GSTREAMER_PLAYBIN_FLAGS=4' > /var/lib/environment/nemo/61-subtitles.conf
```

then reboot. The package does not do it for you.

## Screenshots

Taken on the Jolla Phone (2026) in the stock Gallery with my own video controls. **The controls are a [separate patch](https://forum.sailfishos.org/t/37246), not part of this package.**

<table>
  <tr>
    <td width="50%"><img src="screenshots/video-controls/audio-tracks.jpeg" alt="List of audio tracks over the film"><br><b>Audio tracks</b>: pick the language or the commentary</td>
    <td width="50%"><img src="screenshots/video-controls/subtitles.jpeg" alt="List of subtitle languages over the film"><br><b>Subtitles</b>: pick the language</td>
  </tr>
  <tr>
    <td width="50%"><img src="screenshots/video-controls/brightness.jpeg" alt="Brightness indicator at 8 %"><br><b>Brightness</b>: slide on the left side</td>
    <td width="50%"><img src="screenshots/video-controls/volume.jpeg" alt="Volume indicator at 67 %"><br><b>Volume</b>: slide on the right side</td>
  </tr>
</table>

<sub>Film: <i>Elephants Dream</i>, © 2006 Blender Foundation / Netherlands Media Art Institute, CC-BY 2.5, <a href="https://www.elephantsdream.org">www.elephantsdream.org</a></sub>

## Over the network

The package only decodes: it does not care where the file comes from. Everything marked ✅ in the network column was played over Wi-Fi from SMB 3.1.1 shares in Lautta 1.1.2, with picture, sound and a few jumps each time. For the common formats I used real films; VP9, VP8, Theora, H.263, MPEG-1, MS-MPEG4 v2, FLAC, Speex, MP2 and ALAC were short test clips.

## Seeking no longer hangs

With AV1 or picture subtitles, jumping in a film could freeze the application ("not responding"). The video sink (`droideglsink`) offers a pool of only two images to software decoded video: on a jump, the application waits for the video converter, which waits for a free image. While one of the added video or subtitle formats plays, the package raises this to six, in memory only. The proper fix belongs in gst-droid.

One case is not covered: H.264 or H.265 with **text** subtitles. I had the same hang there in the Gallery in early December, and fixed it on my phone in my own Gallery module, not in this package. In Lautta I did not see it with two such films (SRT and ASS).

## Good to know

- **No system file is replaced.** The package adds two GStreamer plugins and their licences.
- **Everything added is decoded by the processor.** The video chip of this phone has no AV1 decoder. For 1080p, AV1 takes about 1.2 to 1.7 cores out of 8 and picture subtitles 0.5 to 0.9. I have not measured the effect on the battery.
- **Tested only on the Jolla Phone (2026)**, aarch64, Sailfish OS 5.2.0.22 and 5.2.0.23. It needs GStreamer 1.26, so older releases are out.
- My phone also has my own Gallery patch for choosing subtitle and audio tracks. The package does not need it, but I have not tested the Gallery without it.
- After a Sailfish OS update that changes GStreamer, it may have to be rebuilt.

## Install

Download the RPM from the [release page](https://github.com/bigbob-fun/sailfishos-gst-extra-codecs/releases/latest), then in the folder where it was saved:

```
devel-su rpm -U gst-extra-codecs-1.0.2-1.bigbob.fun.aarch64.rpm
```

Close and reopen the player. To remove it: `devel-su rpm -e gst-extra-codecs`.

## Build

With the Sailfish OS SDK, in the build shell of an aarch64 target that has `meson`, `ninja` and the GStreamer development packages (see `BuildRequires` in the spec):

```
./fetch-sources.sh          # downloads the four upstream archives and checks them
sfdk build-shell ./build.sh # the RPM ends up in RPMS/aarch64/
```

| File in `rpm/` | Purpose |
|---|---|
| `gst-extra-codecs.spec` | whole build: static dav1d and FFmpeg (missing decoders only), then the two plugins |
| `0001-gst-libav-keep-only-the-missing-decoders.patch` | registers only the missing decoders; makes dav1d work through gst-libav |
| `0002-dvdspu-silent-property-and-sink-pool.patch` | `silent` property, so that hiding subtitles does not rebuild the video chain |
| `rename-types.sh` | own element names (`avxdec_*`), to live next to the stock gst-libav |
| `sinkpool.c` | the larger image pool that avoids the hang on seek |

## Licences

| Part | Licence |
|---|---|
| gst-libav 1.26.11, FFmpeg 7.1.6 (built without its GPL parts), `sinkpool.c` | LGPL-2.1-or-later |
| dvdspu, from gst-plugins-bad 1.26.11 | LGPL-2.0-or-later |
| dav1d 1.5.5 | BSD-2-Clause |

Some of these formats may be covered by patents in some countries.

Discussion and feedback: [forum.sailfishos.org/t/38372](https://forum.sailfishos.org/t/38372)

*(Written with help from Claude Code; tested and checked by me.)*
