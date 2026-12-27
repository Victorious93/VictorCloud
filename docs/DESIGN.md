# VictorCloud design

Status: design only. Nothing here is built or tested on hardware. [Certain]

## Goal

Use an external or SATA drive as private home storage that VictorLinux can reach over the home network, controlled from a phone.

## 1. Raspberry Pi 4 or Pi 5 with a USB drive (main server)

- **Hardware:** a Pi 4 or Pi 5 with a USB 3 drive: a USB-to-SATA adapter with a SATA drive, or an external HDD or SSD.
- **Default services:** SMB (Samba) for file shares, and SFTP (OpenSSH) for secure file transfer.
- **Optional:** Syncthing for folder sync. Nextcloud as an optional web UI.
- **Power:**
  - A 2.5 inch drive may need a powered USB hub on a Pi 4, because the Pi may not supply enough power over USB.
  - A 3.5 inch SATA drive needs its own power supply.
- **File system:**
  - ext4 is recommended if the drive stays on the Pi.
  - exFAT is better if the drive moves between computers.
- **Encryption:** optional LUKS encryption for the drive.
- **Install:** write Raspberry Pi OS to a microSD card, then run a setup script (planned in VC-02).

## 2. Old Android phone with an OTG drive (second server)

- **Host:** Termux on the phone. The Termux-based repo [Victorious93/VictorSuite](https://github.com/Victorious93/VictorSuite) is a possible host later.
- **Services:**
  - sshd / SFTP on port 8022 (the Termux default).
  - `rclone serve` as WebDAV or SFTP.
  - Syncthing.
- **Limits:**
  - Without root, apps cannot use ports below 1024, so standard SMB (port 445) and SSH (port 22) are not available.
  - Drive access through the Android storage permission and the Storage Access Framework (SAF) is limited. Some drives or folders may not be reachable from Termux.
  - Hard drives need a powered OTG hub or a Y-cable, because the phone cannot power them.
  - Keep the phone plugged in safely and watch its heat, because an old phone that stays charging and serving files can get hot.

## 3. ESP32

- An ESP32 is not the storage server. Its USB host is slow and it has little RAM. [Likely]
- Optional helper only, later: wake the Pi with wake-on-LAN, report drive or power status, and answer VB1 status.

## 4. VictorLinux client

- Mount the share with SMB (cifs) or SFTP (sshfs), or sync folders with Syncthing.
- Credentials are entered on the device by the owner. They are never stored in this repo.

## 5. Phone app (future)

- An Android app that shows drive space, whether the server is on or off, and connected devices, and can start or stop the server.
- It may also be offered inside the VictorBridge Android Manager. Both apps stay standalone.

## 6. Security

- Home network (LAN) only by default.
- Access from outside the home only through the owner's own VPN, such as WireGuard or Tailscale.
- Never open ports to the internet by default.
- Use a separate share user with its own password, entered on the device.

## 7. Bench checks needed later

- Pi 4 and Pi 5: drive detected over USB 3, mounted after reboot, SMB and SFTP read and write from VictorLinux.
- Power: 2.5 inch drive on a Pi 4 with and without a powered hub; 3.5 inch drive with its own power.
- Speed: copy speed over SMB and SFTP on the home network.
- Old phone: OTG drive seen by Termux, SFTP on port 8022, WebDAV, heat and charging over a long run.
- Security: shares not reachable from outside the home network; VPN access works.
- Encryption: LUKS drive unlocks after reboot as planned.
