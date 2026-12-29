# HaGeZi Pro++ for ESP32 DNS ad blockers

This repository builds an ADBL v2 blocklist for compatible ESP32 firmware. It combines HaGeZi Pro++ with StevenBlack Hosts and hostsVN. The output contains hashes of domain names, generated from public lists.

- Blocklist: https://raw.githubusercontent.com/himediaq10pro2017/esp32-proplus-blocklist/main/blocklist.bin
- Exact source revisions: [blocklist-sources.txt](blocklist-sources.txt)
- Build recipe: [.github/workflows/blocklist.yml](.github/workflows/blocklist.yml)

GitHub Actions requests a daily build at 16:23 Vietnam time (09:23 UTC), 9 hours and 37 minutes before the 02:00 device update. GitHub may delay scheduled builds. If downloading a source or validating the output fails, the previous published list remains available.

## Source and licenses

- [HaGeZi DNS Blocklists](https://github.com/hagezi/dns-blocklists), GPL-3.0. See [license](LICENSE-HAGEZI.txt). The combined binary is distributed under GPL-3.0.
- [StevenBlack Hosts](https://github.com/StevenBlack/hosts), MIT. See [license](LICENSE-STEVENBLACK.txt) and upstream source notices.
- [hostsVN](https://github.com/bigdargon/hostsVN), MIT. See [license](LICENSE-HOSTSVN.txt).
- The builder is derived from [esp32-s3-adblock](https://github.com/denzilrdz/esp32-s3-adblock), MIT. See [license](LICENSE-BUILDER.txt).

To rebuild, run `python build_blocklist.py blocklist.bin` followed by the URLs in `blocklist-sources.txt`. The header includes a build timestamp, so builds from the same sources can have different file hashes with identical list contents.
