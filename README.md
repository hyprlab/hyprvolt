<p align="center">
  <img src="hyprvolt/static/img/icon-512.png" width="120" alt="Hyprvolt logo">
</p>

<h1 align="center">Hyprvolt</h1>

<p align="center">
  IT documentation for on-premise infrastructure.
</p>

<p align="center">
  <a href="https://hyprlab.co">Website</a> ·
  <a href="docs/FEATURES.md">Features</a> ·
  <a href="docs/DOCUMENTATION.md">Documentation</a> ·
  <a href="https://github.com/hyprlab/hyprvolt/releases">Releases</a> ·
  <a href="https://hub.docker.com/r/hyprlab/hyprvolt">Docker Hub</a>
  <br>
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-blue">
</p>

---

> [!IMPORTANT]
> **Hyprvolt has a successor: [Punchdown](https://github.com/hyprlab/punchdown).**
> Hyprvolt is no longer developed and gets no more fixes, security fixes
> included. Use Punchdown for a new install. If you already run Hyprvolt, Punchdown
> imports its backups: records, documents, attached files, tags and passwords.
> **[How to move to Punchdown →](docs/DOCUMENTATION.md#moving-to-punchdown)**

Hyprvolt documents what an on-premise business, organization or homelab
runs: where each box is, what sits in which rack unit, when its warranty
ends, which IP is free on which VLAN, how things depend on each other, and
the runbooks that explain them. It is a self-hosted web app that runs in one
Docker container with its data in a single SQLite volume.

## Features

- Sites, buildings, rooms, racks and shelves, with rack elevations front and
  rear that flag overlaps and anything that no longer fits.
- Servers, network gear, UPSes, storage and desks with serials, asset tags,
  warranties, specs and a lifecycle, and the hypervisors, VMs, containers and
  compose stacks that run on them.
- VLANs, subnets with a map of used and free addresses, ports and cables
  traced end to end, and a network diagram drawn from the cables.
- Services, software and license seats, vendors, people and contracts, TLS
  certificates read from the servers that serve them, and backup jobs whose
  scripts report each run.
- A guide that documents a site step by step, from its rooms out to the
  endpoints and the cables between them.
- Typed links between any two records, and a view of what breaks if one goes
  down, which maintenance windows use to show everything they take down.
- A Markdown knowledge base whose documents attach to records, link to them
  with `[[slug]]`, and download as PDFs.
- A secrets vault: passwords and keys on any record, encrypted with a key kept
  out of the database, each reveal recorded.
- Attachments, pictures, tags, custom fields, a change log and a full history
  on every record, with delete and Undo, and search across everything with
  Ctrl K.
- Printable labels and asset tags with QR codes, CSV import and export, a JSON
  export of everything, and a JSON API with per-user tokens.
- Viewer, editor and admin roles, a module system for new kinds of records,
  and backups made, scheduled and restored from Settings.

**[All features →](docs/FEATURES.md)**

## Installing

Hyprvolt needs Docker with Docker Compose. Download the compose file and start
it:

```sh
curl -O https://raw.githubusercontent.com/hyprlab/hyprvolt/main/docker-compose.yml
docker compose up -d
```

Then open http://localhost:8101. The first visit opens the setup wizard, which
creates the admin account; there is no default account or password. An empty
instance offers to load a demo homelab to look around in.

Configuration, the beta channel, reverse proxies, updating and backups are in
[docs/DOCUMENTATION.md](docs/DOCUMENTATION.md).

## Documentation

| | |
| --- | --- |
| [Features](docs/FEATURES.md) | The full feature list |
| [Documentation](docs/DOCUMENTATION.md) | Installing, configuration, records, the knowledge base, the API, secrets, backups, commands, troubleshooting |
| [Architecture](docs/ARCHITECTURE.md) · [Modules](docs/MODULES.md) | How the pieces fit and why, and writing a module |
| [Design](docs/DESIGN.md) | The design system: tokens, components and interface rules |
| [Contributing](docs/CONTRIBUTING.md) · [Releasing](docs/RELEASING.md) | How to contribute, and the beta and stable channels |
| [Security](docs/SECURITY.md) · [Credits](docs/CREDITS.md) | What the app defends against, how to report a problem, and who made what |
| [Changelog](CHANGELOG.md) | What changed in each release |

## Privacy

Everything Hyprvolt stores, records, attachments and backups, stays on your
server, and it sends no telemetry. Secrets are encrypted with a key that is
kept out of the database and out of backups. The only connections it makes on
its own are TLS handshakes to the servers whose certificates you ask it to
check, and requests to Cloudflare when Turnstile is turned on. There is more in
[SECURITY.md](docs/SECURITY.md#what-the-app-defends-against).

## AI notice

Hyprvolt is built by a human maintainer who uses generative AI as a
development tool. The maintainer decides what gets built, reviews the results,
tests every release and signs off on everything that ships. The app itself
contains no AI and makes no requests to AI services.

Bug reports and pull requests are welcome whether or not AI tools were
involved, and everything merged is reviewed by a person.

## Contributing

Hyprvolt is maintained by Hyprlab with the help of the open source community.
Bug reports, feature requests, design feedback, new modules and code are all
welcome, and a clear bug report is often as useful as a patch.
**[How to contribute →](docs/CONTRIBUTING.md)**

## Contact & support

- Website: [hyprlab.co](https://hyprlab.co)
- Issues: [github.com/hyprlab/hyprvolt/issues](https://github.com/hyprlab/hyprvolt/issues)
- Email: [hyprlab@proton.me](mailto:hyprlab@proton.me)
- Security issues: see [SECURITY.md](docs/SECURITY.md)
- [Buy me a coffee](https://buymeacoffee.com/hyprlab)

## License

Hyprvolt is free software, released under the [MIT License](LICENSE). The font
and the technology marks it bundles are listed in
[docs/CREDITS.md](docs/CREDITS.md).

© 2026 Hyprlab
