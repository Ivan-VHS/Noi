# Security

- Keep FFmpeg / FFplay / FFprobe updated; media decoders process untrusted files and streams.
- Do not load arbitrary binary plugins or execute code from user mods. `.noi-mod` packages contain exactly one root `manifest.json` with bounded filter data; embedded `.dll`, `.so`, `.dylib`, executable or other payload entries are rejected. Native FFmpeg components remain separately packaged vendor binaries, never user-mod extensions.
- Keep URLs and local paths passed to FFmpeg in argument arrays, never through a shell command string.
- Logs and preferences are stored locally in the platform Noi configuration directory.
- No telemetry, account or cloud library service is included.
- For bundled FFmpeg distributions, preserve the exact vendor build metadata, license and required notices.
