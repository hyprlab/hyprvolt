# Features

Everything Hyprvolt does. The [README](../README.md) has the short version,
and [DOCUMENTATION.md](DOCUMENTATION.md) covers setting it up and using it.

## Records

- Records of every kind share one interface: cards or a list with filters and
  live counts in the sidebar, a detail sheet with Overview, Relationships,
  Documents, Attachments and History tabs, and one form. A setting in
  Settings > Appearance shows a record one section at a time instead.
- A Filter button above every list narrows it by status, tag, type, or to
  archived records only, each with how many records it would show.
- Search across everything with Ctrl K, including the words in attached text
  files and PDFs, DNS names and MAC addresses.
- Typed links between any two records, in both directions, and a view of what
  breaks if a record goes down, as a list or as a diagram that folds and
  zooms. What something runs on, and the cables between devices, count as
  dependencies too.
- Every record with links or cables has a Neighborhood tab drawing what it is
  linked to and what is linked to it. Resting the pointer on a record in a
  diagram shows a card of what it is.
- Attachments on any record, included in every backup, and pictures: a
  featured image at the top of the Overview and on the record's card, and a
  viewer that moves through a record's images.
- Tags shared by every module, managed in Settings > Tags (rename, merge,
  remove, each with Undo), and custom fields an admin adds to any kind of
  record.
- A full history of every change on every record.
- Long text, such as notes and documents, is edited where it is read, with a
  toolbar for headings, lists, checklists, code, links and document links.
- A record can be changed into another kind after it is saved, such as a room
  into a building or a VM into an LXC container, keeping its links, files and
  history.
- Delete with Undo; deleted records stay under Recently deleted until they are
  purged. Records can be archived.
- Phone numbers and email addresses are links.

## Places

- Sites, buildings, rooms, racks and shelves, with breadcrumbs on everything
  that has a place.
- Rack elevations show what occupies each unit on the front and rear, and flag
  overlaps and anything that no longer fits; a sidebar filter lists the racks
  with conflicts. The form of anything that goes in a rack has its rack
  position.

## Hardware

- Servers, network gear, firewalls, access points, UPSes, NAS, storage,
  workstations and desks, printers, IP phones, IP cameras and peripherals, with
  make, model, serial, asset tag, purchase, warranty, specs and a lifecycle
  status from ordered to disposed.
- Sidebar filters list hardware whose warranty ends soon or is over.
- A UPS records its capacity, runtime and the equipment it powers.
- Where the internet comes in is the modem, router or firewall the line plugs
  into, with the line's circuit ID, speeds and addresses.

## Virtual

- Clusters, hypervisors, virtual machines, LXC containers, Docker hosts,
  compose stacks and containers, with resources, operating system, and what
  each runs on.
- A server or NAS can be marked as running a hypervisor.
- A hypervisor's or cluster's Guests tab weighs the vCPUs and memory given to
  running guests against the hardware.
- Operating system fields suggest known operating systems as you type.

## Network

- Networks, VLANs, subnets, IP addresses, wireless networks, VPN tunnels and
  domains. A site can be more than one network, such as two buildings with
  their own internet line and addresses.
- A device's IP addresses, and their MAC addresses, are typed into its own
  form, and each becomes an IP address record in its subnet.
- A subnet's Addresses tab shows every address as used, reserved, held for
  DHCP or free, and a dashboard card shows how full each subnet is.
- Ports with their speed, PoE and VLANs, cabled to other devices' ports, or a
  device cabled as a whole. A cable path is traced end to end through patch
  panels.
- Wireless bridges, MoCA adapters and wireless extenders as network gear.
- A network diagram drawn from the cables, from the internet side down, for a
  building, a network or the whole site.
- Domains hold DNS records written down by hand, linked to the devices their
  addresses belong to. Sidebar filters list IP addresses with no device and
  domains due for renewal.

## Services, software and vendors

- Services with their address, ports, users, importance, what they run on
  (including a cloud service) and their domain, and a dashboard card for the
  important ones and any that are degraded or down.
- Import services from a Homepage (gethomepage.dev) dashboard, matched to the
  container, VM or server each one runs on.
- Software titles and where each is installed, at which version; installations
  behind the current version are marked.
- Licenses count the seats in use against the seats owned, and sidebar filters
  list licenses over their seats or due for renewal.
- Vendors with support and account numbers, the people there, and contracts
  with their term, notice period and cost. Hardware, software, services,
  networks and domains name their supplier and contract.

## Certificates and backups

- TLS certificates with the names they cover, issuer, dates, key and
  fingerprint, and the services they secure.
- A certificate is read from PEM text or from the server that serves it; given
  an address, the app checks it once a day and takes in a renewed certificate
  by itself.
- Certificates are reminded of before they expire, and sidebar filters list
  those expiring soon and those whose check failed.
- Backup jobs with what each backs up, where to, its schedule, retention and
  restore tests, and a status that follows its runs, from Succeeding to
  Failing or Overdue. Backup scripts report each run with an API token.

## Maintenance and changes

- Maintenance windows with start and end, expected impact, who does it,
  whether users were told, and a plan. The Impact tab lists everything that
  goes down with it.
- A change log on every record: when, what kind, who, what and why, and the
  window it was part of.
- The dashboard lists the maintenance of the next 30 days and the changes of
  the past week.

## Setting up a site

- A guide that documents a site step by step: rooms, racks, vendors, VLANs,
  subnets, wireless networks, network gear and where the internet comes in,
  servers, hypervisors, virtual machines, services, endpoints, UPSes, cables
  and VPN tunnels.
- Each step lists what is recorded as rows changed in place, each change saved
  as it is made, with a What goes here button explaining the step.
- Suggest cables works out the cabling from the gear and where each piece is,
  and labels the cables by the network they are on.
- The last page offers to start the site's runbook: a draft knowledge base
  document that links to everything the guide recorded.

## Knowledge base

- Markdown documents that attach to any record and link to records with
  `[[slug]]`, with suggestions as you type `[[`.
- Documents can be pages of another, in an order, and list the documents that
  link to them.
- Headings get anchors and a contents list, fenced code is colored for its
  language, and task lists show as checkboxes.
- A document downloads as a PDF in one click, or prints, laid out as paper.
- A document can be restricted to editors and admins, or to the people with
  access to secrets.

## Secrets

- A secrets vault: passwords, API keys, SSH keys and license keys in a Secrets
  tab on any record, encrypted with a key kept out of the database, shown or
  copied on request, each time written to the history.
- Admins always see secrets; viewers and editors see them when an admin gives
  them access.

## Dashboard, reminders and labels

- The dashboard counts what is documented, shows what changed lately, how full
  each rack is, and a Coming up card of warranties, license renewals, contract
  ends, domain renewals and UPS battery dates.
- Printable labels with a QR code that opens the record, on Avery 5160 and
  L7160 sheets and 62 × 29 mm labels, and 4 × 1 in asset tags with the
  organization's logo, asset tag, serial, management IP and MAC address.
  Labels also download as PDFs at their real size.

## Import, export and the API

- Any list exports as CSV, as it is filtered and searched.
- Editors import records from CSV: match the columns to fields, check what the
  import will do without saving anything, then import.
- Export the whole instance as JSON, without password hashes, secret values or
  token hashes.
- A JSON API for scripts, with per-user tokens that can be limited to reading
  and never reveal a secret. Records can be found and written by slug, so an
  import can run again without making copies.

## Running it

- Accounts have a role: viewers read everything, editors also change the
  documentation, admins also manage users and the instance. The documentation
  belongs to the instance, not to one account.
- A setup wizard creates the first admin; there is no default password.
- A module system, so new kinds of records arrive without changes to the core.
  Modules are turned on and off, and the sidebar reordered, in Settings >
  Modules.
- A demo homelab to try it on, from an empty dashboard or `flask seed-demo`.
- Backups made, scheduled, downloaded, uploaded and restored from Settings >
  Backups, and a restore can be undone.
- Optional Cloudflare Turnstile on sign-in and sign-up, set up in Settings >
  Security.
- Light and dark themes, and a time zone set in Settings > Admin.
- Stable and beta channels, chosen with `IMAGE_TAG`.
