# MusicLife Mac

Native SwiftUI macOS starter app for Intel Macs. The project implements standard UPnP/DLNA discovery and basic renderer controls; it is not a port of Harman's proprietary code and does not include Airable services or credentials.

## Build
GitHub Actions reconstructs the uploaded source archive from `archive-parts/part-*.b64`, applies the Network.framework callback compatibility patch in `scripts/fix_network_api.py`, and builds the Intel app.

The workflow is in `.github/workflows/build-macos.yml`. Download the latest `MusicLifeMac-macOS-Intel` artifact from the Actions run.

## Implemented
- SSDP multicast discovery
- UPnP device description parsing
- AVTransport Play / Pause / Stop / SetAVTransportURI
- RenderingControl SetVolume

## Not implemented
- Local file serving / HTTP media server
- Airable browsing, login, search or streaming
- Harman-specific APIs
- Playlists, artwork, queue, favorites, pairing or authentication

Target: macOS 13.0+, x86_64. The app is unsigned and not sandboxed. Review security, privacy, signing, notarization and distribution settings before wider use.
