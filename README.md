# VictorCloud

VictorCloud turns an external or SATA drive into your own private home cloud. Plug the drive into a Raspberry Pi, or into an old Android phone with an OTG cable, and [VictorLinux](https://github.com/Victorious93/VictorLinux) can use it as storage over your home network. Your phone is the controller.

## Status

Design only. Nothing is built, and nothing has been tested on hardware. [Certain]

- Implemented: no. Only the design documents are in this repo.
- Built: no.
- CI-tested: only a simple docs check runs in CI.
- Physically verified: no.

## How it works

1. **Server:** a Raspberry Pi 4 or Pi 5 with a USB drive is the main server. It shares the drive with SMB (Samba) and SFTP (OpenSSH). An old Android phone with an OTG drive can be a second, lighter server using Termux.
2. **Client:** VictorLinux mounts the share over SMB or SFTP, or syncs folders with Syncthing.
3. **Controller:** a future Android app shows drive space, whether the server is on or off, and who is connected, and can start or stop the server. It may also be offered inside the VictorBridge Android Manager.
4. **Network:** home network only by default. Access from outside the home goes only through your own VPN, such as WireGuard or Tailscale.

An ESP32 is not used as the storage server. It may later act as a small helper, for example to wake the Pi or report status.

See [docs/DESIGN.md](docs/DESIGN.md) for details and [ROADMAP.md](ROADMAP.md) for the task list.

## Related repos

- [VictorBridge catalog](https://github.com/Victorious93/VictorBridge/tree/main/catalog): lists VictorCloud as a Raspberry Pi catalog entry.
- [VictorLinux](https://github.com/Victorious93/VictorLinux): the client that uses the storage.
- [VictorSuite](https://github.com/Victorious93/VictorSuite): a Termux-based app that could host the old-phone server later.

VictorCloud is standalone. Links to other fleet apps are optional.

## Security checks

`.github/workflows/security-scan.yml` scans for committed secrets (gitleaks, full git history) and known-vulnerable dependencies (osv-scanner, plus direct Gradle dependencies) on every pull request, on pushes to `main` and weekly. It is report-only: findings show as warnings and in the run summary, with secret values redacted, and never block a merge.
