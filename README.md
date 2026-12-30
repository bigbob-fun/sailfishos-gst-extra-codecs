# gst-extra-codecs: more video, audio and subtitle formats for Sailfish OS

Some of my films had no picture, no sound or no subtitles on the Jolla Phone (2026): Sailfish OS has no decoder for AV1, E-AC3, DTS or TrueHD, and cannot draw the picture subtitles of Blu-rays and DVDs.

Since 1.1.0 it also plays the **4K** videos that the video chip refuses, and gives the Gallery the missing **thumbnails** of HEVC and AV1 videos.

**gst-extra-codecs** is one RPM that adds them to GStreamer, so the applications that play through it get them without being changed. I use it with the stock **Gallery** for files on the phone and with [Lautta](https://github.com/muhnschein/lautta) for films on a network share.

<p align="center">
  <img src="screenshots/video-controls/name-size-resolution.jpeg" width="85%" alt="A film with subtitles in the Gallery of the Jolla Phone; its name, size and resolution are at the top left">
</p>

## Download

For everything shown here, install the **two packages**. Both files are on [**this download page**](https://github.com/bigbob-fun/sailfishos-video-controls/releases/latest).

| Package | What it brings |
|---|---|
| **gst-extra-codecs** | the formats: AV1, E-AC3, DTS, TrueHD, 4K, Blu-ray and DVD subtitles |
| **sailfishos-video-controls** (new, 28 December) | the buttons: choice of the **audio track** and of the **subtitles**, gestures, in Gallery and Lautta |

You need Patchmanager 3.x for the second one. As root (`devel-su`), download the [release](https://github.com/bigbob-fun/sailfishos-video-controls/releases/latest) into a dedicated folder and install the two files from there:

```
mkdir -p ~/bigbob-deployments && cd ~/bigbob-deployments && rm -f ./*.rpm
curl -fsSL https://api.github.com/repos/bigbob-fun/sailfishos-video-controls/releases/latest | grep -oE '"browser_download_url": *"[^"]+\.rpm"' | cut -d '"' -f4 | while read -r u; do curl -JLO "$u"; done
rpm -U ./gst-extra-codecs-*.rpm ./sailfishos-video-controls-*.rpm
```

Then turn on the two patches in **Settings → Patchmanager** and **restart the phone**. The details, and how to remove it, are in the [README](https://github.com/bigbob-fun/sailfishos-video-controls#install).

## What plays

✅ = played by me on the phone with this package · 🔧 = decoded without error on the phone from the command line, not watched · ❌ = not supported

| Format | Stock Sailfish OS | With the package | Local file (Gallery) | Network, SMB (Lautta) |
|---|:---:|:---:|:---:|:---:|
| **🎬 VIDEO** | | | | |
| **AV1** | ❌ | **added**, software | ✅ | ✅ |
| **MS-MPEG4 v1/v2/v3** (old DivX 3) | ❌ | **added**, software | ✅ v3, 🔧 v1 and v2 | ✅ v2 and v3 |
| **H.264, HEVC, VP9 in 4K** (above 2560x1440) | ❌ | **added**, software | ✅ | ✅ VP9 and HEVC 10-bit |
| **H.264, HEVC, VP9 in 4:2:2 or 4:4:4, greyscale H.264 and HEVC, 12-bit HEVC** | ❌ | **added**, software | 🔧 | not tested |
| H.264 up to 2560x1440 | hardware | unchanged | ✅ | ✅ |
| H.265 / HEVC up to 2560x1440, 10-bit included | hardware | unchanged | ✅ | ✅ |
| VP9 up to 2560x1440 | hardware | unchanged | 🔧 | ✅ |
| MPEG-4 (DivX 4/5, Xvid), MPEG-1/2, VP8, Theora, H.263 | software | unchanged | 🔧 | ✅ |
| WMV / VC-1 | ❌ | ❌ | ❌ | ❌ |
| **🔊 AUDIO** | | | | |
| **E-AC3** (Dolby Digital Plus) | ❌ | **added** | ✅ | ✅ |
| **DTS** | ❌ | **added** | ✅ | ✅ |
| **TrueHD** | ❌ | **added** | ✅ | ✅ |
| AC3 (Dolby Digital) | yes | unchanged | ✅ | ✅ |
| AAC | yes | unchanged | ✅ | ✅ |
| Opus | yes | unchanged | ✅ | ✅ |
| MP3 | yes | unchanged | ✅ | ✅ |
| MP2, FLAC, ALAC (in MP4, not in MKV), Vorbis, Speex | yes | unchanged | 🔧 | ✅ |
| WMA | ❌ | ❌ | ❌ | ❌ |
| **💬 SUBTITLES INSIDE THE FILE** | | | | |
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

then reboot. **sailfishos-video-controls** does it for you; gst-extra-codecs alone does not.

## Screenshots

Taken on the Jolla Phone (2026) in the stock Gallery with my own video controls. **The controls come with the second package, [sailfishos-video-controls](https://github.com/bigbob-fun/sailfishos-video-controls).**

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

## 4K

The video chip of the Jolla Phone (2026) stops at 2560x1440, and the player gives up on anything larger ("Could not configure supporting library"). The package decodes these videos on the processor instead, **and only these**: everything the chip can play stays on the chip.

The processor does not shrink the picture: the full 4K picture goes to the display, where the graphics chip scales it to the screen. What costs is the decoding, plus a conversion to 8 bits for 10-bit videos.

My clips were smooth in the Gallery, and over SMB in Lautta for VP9 and HEVC 10-bit. With sound they stayed in sync, after a jump too. They last 45 seconds: I have not played a whole 4K film.

My 4K HEVC clips are 15 to 20 Mbit/s. Full 4K Blu-ray copies have a much higher bitrate: a user reports that they start, but are choppy, with all 8 cores above 90%. For these, a 1080p version is the better choice.

On any other phone, the hardware decoder keeps the first place and these decoders are only a fallback. I could not test that.

## Processor and heat

Measured on the phone, on battery, screen on, video in full screen and sound on the speaker at low volume, 40 seconds each. "Cores" is the average work of the player, out of 8 cores. The temperature is the hottest sensor inside the phone, not the case.

| What plays | Decoded by | Cores | Hottest sensor |
|---|---|---|---|
| Nothing, screen on | | | 36 °C |
| HEVC 1080p 10-bit, no sound | video chip | 0.3 | 43 °C |
| H.264 1080p film + AC3 5.1 | video chip | 0.6 | 44 to 49 °C |
| E-AC3 5.1, sound only | software | 0.1 | 39 °C |
| DTS 5.1, sound only | software | 0.2 | 42 °C |
| TrueHD 5.1, sound only | software | 0.4 | 43 °C |
| MS-MPEG4 v3, 720x404, no sound | software | 0.3 | 42 °C |
| AV1 1080p 10-bit, no sound | software | 1.3 | 41 °C |
| AV1 1080p film + Opus 5.1 | software | 1.2 | 43 to 52 °C |
| 4K H.264, no sound | software | 1.4 | 55 °C |
| 4K VP9 + Opus stereo | software | 1.5 | 53 °C |
| 4K HEVC 8-bit, no sound | software | 1.7 | 55 °C |
| 4K AV1 10-bit, no sound | software | 2.2 | 64 °C |
| 4K HEVC 10-bit + E-AC3 5.1 | software | **3.6** | **76 °C** |

- Each run started between 36 and 43 °C. Where there are two temperatures, I measured the film several times.
- These figures come from a small test player that uses the same video component as the Gallery. In the Gallery and Lautta themselves, the last clip took 4.0 and 3.7 cores, at 73 and 72 °C.
- Longer videos will heat the phone more. I have not measured the battery.

## Video thumbnails

The Gallery showed no thumbnail for HEVC and AV1 videos. They are drawn by a small Sailfish OS program, `/usr/bin/thumbnaild-video`, whose path cannot be changed. The package installs the same program, source unchanged, built with an FFmpeg that knows these formats. I compared both on 35 videos: 26 thumbnails identical to the byte, and the 9 that failed (all HEVC) now work, like two AV1 clips tried afterwards.

- The original is kept, and comes back when the package is removed.
- After a system update of that program, the package saves the new one and takes its place again.
- Past failures are remembered by the system as empty files; they are deleted at install, so that the Gallery tries again. Close and reopen it.
- `/usr/libexec/gst-extra-codecs/video-thumbnails.sh status` tells which one is in place; `devel-su` and `disable` instead of `status` puts the original back and keeps the codecs, until the next update.

## Over the network

The package only decodes: it does not care where the file comes from. Everything marked ✅ in the network column was played over Wi-Fi from SMB 3.1.1 shares in Lautta 1.1.2, with picture, sound and a few jumps each time. For the common formats I used real films; VP9, VP8, Theora, H.263, MPEG-1, MS-MPEG4 v2, FLAC, Speex, MP2, ALAC and the two 4K videos were short test clips.

## Seeking no longer hangs

With AV1 or picture subtitles, jumping in a film could freeze the application ("not responding"). The video sink (`droideglsink`) offers a pool of only two images to software decoded video: on a jump, the application waits for the video converter, which waits for a free image. While one of the added video or subtitle formats plays, the package raises this to six, in memory only. The proper fix belongs in gst-droid.

One case is not covered: H.264 or H.265 with **text** subtitles. I had the same hang there in the Gallery in early December. **sailfishos-video-controls** fixes it there; gst-extra-codecs alone does not. In Lautta I did not see it with two such films (SRT and ASS).

## Good to know

- **One system file is replaced**, the video thumbnail program (see above). The rest is added: two GStreamer plugins, a script and licences.
- **Everything added is decoded by the processor.** The video chip of this phone has no AV1 decoder. See "Processor and heat" above. Picture subtitles add 0.5 to 0.9 core in 1080p.
- **Tested only on the Jolla Phone (2026)**, aarch64, Sailfish OS 5.2.0.22 and 5.2.0.23. It needs GStreamer 1.26, so older releases are out.
- Alone, this package plays the default audio track. To choose another one, add **sailfishos-video-controls**. I have not tested the Gallery without it.
- After a Sailfish OS update that changes GStreamer, it may have to be rebuilt.

## Install

As root (`devel-su`), download the [release](https://github.com/bigbob-fun/sailfishos-gst-extra-codecs/releases/latest) into a dedicated folder and install from there:

```
mkdir -p ~/bigbob-deployments && cd ~/bigbob-deployments && rm -f ./*.rpm
curl -fsSL https://api.github.com/repos/bigbob-fun/sailfishos-gst-extra-codecs/releases/latest | grep -oE '"browser_download_url": *"[^"]+\.rpm"' | cut -d '"' -f4 | while read -r u; do curl -JLO "$u"; done
rpm -U ./gst-extra-codecs-*.rpm
```

Close and reopen the player. To remove it: `devel-su rpm -e gst-extra-codecs`.

## Build

With the Sailfish OS SDK, in the build shell of an aarch64 target that has `meson`, `ninja` and the GStreamer development packages (see `BuildRequires` in the spec):

```
./fetch-sources.sh          # downloads the five upstream archives and checks them
sfdk build-shell ./build.sh # the RPM ends up in RPMS/aarch64/
```

| File in `rpm/` | Purpose |
|---|---|
| `gst-extra-codecs.spec` | whole build: static dav1d and FFmpeg, the two plugins, the thumbnail program |
| `0001-gst-libav-keep-only-the-missing-decoders.patch` | registers only the missing decoders, limits H.264, HEVC and VP9 to what the chip refuses; makes dav1d work through gst-libav |
| `0002-dvdspu-silent-property-and-sink-pool.patch` | `silent` property, so that hiding subtitles does not rebuild the video chain |
| `rename-types.sh` | own element names (`avxdec_*`), to live next to the stock gst-libav |
| `sinkpool.c` | the larger image pool that avoids the hang on seek |
| `video-thumbnails.sh` | puts the thumbnail program in place, and the original back |

## Licences

| Part | Licence |
|---|---|
| gst-libav 1.26.11, FFmpeg 7.1.6 (built without its GPL parts), `sinkpool.c` | LGPL-2.1-or-later |
| dvdspu, from gst-plugins-bad 1.26.11 | LGPL-2.0-or-later |
| dav1d 1.5.5 | BSD-2-Clause |
| `thumbnaild-video`, from thumbnaild 0.1.3 | BSD-3-Clause |

Some of these formats may be covered by patents in some countries.

Discussion and feedback: [forum.sailfishos.org/t/38372](https://forum.sailfishos.org/t/38372)

*(Written with help from Claude Code; tested and checked by me.)*
