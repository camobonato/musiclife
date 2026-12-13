# MusicLife Mac

Native SwiftUI macOS starter app for Intel Macs. The project implements standard UPnP/DLNA discovery and basic renderer controls; it is not a port of Harman's proprietary code and does not include Airable services or credentials.

## Source bundle
The original source archive is stored as `MusicLifeMac_Source.zip.b64`. The GitHub Actions workflow decodes and builds it automatically.

## Implemented in this starter
- SSDP multicast discovery
- UPnP device description parsing
- AVTransport Play / Pause / Stop / SetAVTransportURI
- RenderingControl SetVolume

Not implemented: local media hosting, Airable, Harman-specific APIs, playlists, artwork, queue, favorites, pairing/authentication.

Target: macOS 13.0+, x86_64. The app is unsigned and not sandboxed. Review security, privacy, and distribution settings before wider use.
