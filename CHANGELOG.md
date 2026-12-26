# Changelog

All notable changes to Hyprvolt are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## Unreleased

## [1.14.0] — 2026-12-26

This is the last version of Hyprvolt. It gets no more updates or security
fixes. Its successor is [Punchdown](https://github.com/hyprlab/punchdown),
which [imports Hyprvolt backups](https://github.com/hyprlab/punchdown/blob/main/docs/DOCUMENTATION.md#importing-from-hyprvolt).

### Added
- Admins see a notice that this is the last version, with a link to how to move to Punchdown, until they dismiss it. Settings > About links to Punchdown for everyone

### Changed
- A redrawn app icon: the yellow bolt is now a glowing recess in the top of the server unit instead of standing on it. It is the mark on every page, the browser tab's icon and the icon a phone's home screen shows

### Security
- Flask, requests, Markdown, pypdf and Pillow are updated for their published security fixes. Pillow reads the pictures you upload and pypdf the PDFs

## [1.13.3] — 2026-12-23

### Fixed
- Hyprvolt and another app at the same address on a different port no longer sign each other out. Everyone signs in once more after this update

## [1.13.2] — 2026-12-23

### Fixed
- When two people finish the setup of a new instance at the same time, the second is told it is already set up instead of getting a server error

## [1.13.1] — 2026-12-18

### Fixed
- A switch inside a form field is drawn like any other switch, without a text field's border, padding and focus ring

## [1.13.0] — 2026-12-17

### Changed
- Hyprvolt takes its look from the Hyprlab UI kit, shared with the other Hyprlab apps: true neutral greys in place of warm ones, a slate accent in the light theme (yellow stays in the dark), field labels in sentence case, 38px fields with 14px text, segmented controls with the chosen option raised in grey, a neutral fill under the chosen row, the account in a card at the foot of the sidebar, and a sign-in page without a card around it. Printed documents and their PDFs are unchanged

## [1.12.2] — 2026-12-14

### Fixed
- Removing a link between records answers "not found" when either record is one you may not see, as every other way to a restricted record does, instead of removing it and naming the hidden record in its Undo
- A secret on a restricted record can't be revealed, changed or removed by someone who may not see the record
- A list narrowed to a place no longer shows the name of a deleted or restricted record when its number is put in the address
- A certificate check never connects to a link-local address (169.254.0.0/16, where cloud servers answer metadata requests, or fe80::/10), however the address in Check at is written or resolves. Addresses on your own network are checked as before

## [1.12.1] — 2026-12-09

### Changed
- A new app icon: a server unit with a yellow bolt on top and a row of colored lights on its front. It is the mark on every page, the browser tab's icon and the icon a phone's home screen shows

## [1.12.0] — 2026-10-30

### Added
- A 4 × 1 in asset tag shows the equipment's MAC address, under its management IP: the one recorded on the management IP's address record, or else on the first of its ports that has one
- A MAC address box beside each IP address in a device's form, and beside a hypervisor's Management IP in a server's Hypervisor section, so a MAC is typed on the device itself, without opening its IP address record. A MAC typed with dashes, dots or capitals is kept as aa:bb:cc:dd:ee:ff

### Changed
- A 4 × 1 in asset tag no longer shows the make and model, to make room for the MAC address at a size a label printer prints cleanly. The device's own nameplate has them, and the QR code opens the record

## [1.11.1] — 2026-10-30

### Changed
- The small text on a 4 × 1 in asset tag is 2 pt larger, as thermal label printers broke it up. The tag no longer shows the place, which goes out of date when the equipment moves; its QR code opens the record with the place as it is now
- Labels and asset tags print the asset tag, serial number and IP address in Inter, like the rest of the label, with a slashed zero so a 0 is never read as an O

## [1.11.0] — 2026-10-30

### Added
- A 4 × 1 in asset tag also shows the equipment's management IP, under its serial number: the Management IP of the hypervisor a server runs, or else the record's own IP addresses

## [1.10.0] — 2026-10-30

### Added
- 4 × 1 in asset tags for a label printer, one tag a page: the organization's logo and "Property of" name, the asset tag in large type, the record's name, make and model, serial number and place, and a QR code that opens the record. Choose the size on the Print labels page of any list, or use the tag button at the top of a hardware record for its own tag
- Download PDF on the Print labels page makes a PDF of the labels at their real size, for every label size, to print at actual size without the browser's print settings
- Settings > Asset labels, for admins: the organization's name and logo for the asset tags

## [1.9.0] — 2026-10-30

### Added
- A document downloads as a PDF in one click, from the download button at the top of the record (or d): laid out as paper, with its status, last update, tags, the date printed and a link back, a contents list with page numbers, colored code, tables that fit the page, its pictures, the title and page number at the foot of each page, and bookmarks for its headings
- The printer button beside it (or p) opens the same layout to print, choose Letter or A4, or take in the document's pages: all of them, in order, each from a new page behind one contents list, links between them leading there in the PDF

## [1.8.0] — 2026-10-19

### Added
- A Filter button above every list narrows it by status, tag, type, or to archived records only, each with how many records it would show. The button shows how many filters are in use, and Clear filters takes them all off

### Fixed
- A tag in the sidebar lists that tag's records across every module, instead of filtering whichever module was open

## [1.7.0] — 2026-10-16

### Added
- A document's body, a record's notes and other long text are edited where they are read: click into the page and type, with a toolbar for headings, bold, italic, code, links, lists, checklists, quotes, code blocks, dividers and document links. No Edit button, and no Markdown in sight unless the toolbar's Markdown button asks for it. Changes are kept until Save (or Ctrl/Cmd+S); closing the record with changes unsaved asks whether to save or discard them. Text with Markdown the page can't keep exactly (footnotes, HTML) opens as Markdown, so nothing is lost
- The New record window's Markdown boxes have the same toolbar, writing the Markdown
- Settings > Tags, for admins, lists every tag with how many records have it: a tag is renamed on every record by typing over its name, merged into another by giving it that one's name, or removed from every record, each with Undo. A tag added there is offered in every record's Tags field before any record has it

### Changed
- A longer page's contents list is set in the page's own text instead of a box, with an info button saying it is filled in from the page's headings

## [1.6.0] — 2026-10-16

### Added
- A record's Tags field lists every tag in use as soon as the cursor is in it, a tick beside each the record has: a click or Enter ticks or unticks one, typing narrows the list, and a name no tag has yet is offered as a new tag
- The sidebar's Tags can be moved among its groups in Settings > Modules, dragged by their handle like a group (or moved with ↑ and ↓), for every account; they stay last until moved
- Documents can be cross-linked from a list: Choose documents in a document's Linked from tab lists every other document with a filter over it, and those ticked are linked both ways, shown in each one's Linked from tab above the documents that link to it in their text
- Typing [[ in a document's body or a record's notes lists every document under the cursor, narrowed as a name is typed; Enter, Tab or a click writes the link as [[its-slug]]. Link a document, beside the text while it is edited, opens the same list
- Add links in a record's Relationships tab takes several records at once: each one picked (type, then Enter) becomes a chip, Link makes them all with the same kind and note, and the form stays open with the kind kept for the next batch

## [1.5.0] — 2026-10-08

### Added
- VPN tunnels between networks: a network of the kind VPN has an Ends section ticking the routers, firewalls or servers it runs between, from its form or the setup guide's new VPN tunnels step after Cables. The network diagram draws each tunnel between its ends as a long-dashed line in the accent, named on it (with more than two ends, from the hub to each), the diagram page offers each tunnel as a choice of its own, and an end's What breaks lists the tunnels it takes down

### Changed
- The chosen row in the sidebar, Settings, a record's sections and the setup guide's steps is a grey pill with bold text and a short rounded accent bar just outside its left edge, as in the other apps of the family, instead of a bar inside the pill
- The choice of building and network above the network diagram, and of building in the setup guide's Cables step, stays on one line when it doesn't fit: it scrolls sideways, with a mouse wheel or a swipe, and fades at an edge while there is more that way, opening with the chosen one in view
- The network diagram, and the dependency diagram in a record's Relationships tab, stay compact when a switch has many devices plugged in: more than eight endpoints under one device are drawn as a block under it, up to six to a row, joined to it like an org chart, instead of one row as wide as all of them (in the dependency diagram, more than eight of what breaks with it that have nothing of their own). In the network diagram each device is drawn under what it hangs from, so a wireless bridge's far end sits under its near end rather than across the diagram

## [1.4.0] — 2026-10-08

### Added
- The Network diagram page has a choice above the diagram of what to draw: each building with equipment in it, each network (a VLAN, or a subnet on no VLAN), or the whole site, and a Site choice when equipment is in more than one site. A building is drawn with what it is cabled to beyond it; a network with its own devices and those on the way between them
- The setup guide's Cables step lists the cables as a tree from where the internet comes in: under the modem (or the device a line comes in at) its cables, then under the router or firewall its cables, then each switch and patch panel further in, each level indented a step, network gear before the endpoints beside it, and with two lines each its own top
- Resting the pointer on a record in a diagram (the network diagram, the Neighborhood tab and the dependency diagram), or moving the keyboard focus to it, shows a card of what it is: its kind and status, where it is, its fields with something in them, its IP addresses, supplier and internet line, its tags and the start of its notes
- Where the internet comes in is the modem, router or firewall the line plugs into: its Internet line section (Not here or Comes in here) holds the line's circuit ID, its download and upload speeds (each a number with Mb/s or Gb/s chosen beside it), and a Dynamic or Static choice for its IP address, Static showing the line's static IP, its subnet (typed like a subnet's range, with the mask chosen beside it, filling in the gateway), gateway and DNS servers. The ISP is the device's Supplier, with the contract for the line, so its support number is a click away. In the setup guide, the Internet connection step adds each ISP and its modem in one row, with the provider, speeds and addresses; the modem is network gear too, so it is also in the Network gear step, where a router or firewall's line can be switched on as well, and a change in either step shows in the other. The network diagram draws that device first, marked Internet comes in, and a site with two lines has both side by side in the top row; What breaks counts from it. A site with two ISPs has a modem for each, or a router or firewall holding one line and a modem the other
- In the setup guide, a site with equipment in more than one building is cabled a building at a time: the Cables step has a control above its cables listing each building with equipment in it, Not in a building for what is placed in the site itself, and Whole site. A building lists its own cables and draws its part of the network diagram; its From and To offer its own devices and ports first, then every other building's under its name, so anything on the site can be cabled from it; and Suggest cables works out its cabling alone, from its own gateway and core switch
- In the setup guide, the blank row at the end of a step has a Clear button beside Add once anything is typed or chosen in it: it empties the row without adding it, so moving to another step no longer adds what was half typed
- A site can be more than one network, such as two buildings that each have their own internet line, router and addresses: a VLAN or subnet has a Where, the site or a building, also asked in the setup guide's VLANs and Subnets steps, and a subnet on a building's VLAN goes there with it. A device's addresses are in the subnets of the building it is in, so both buildings can use 192.168.1.0/24, and even the same address, without a clash, and each subnet lists only its own building's addresses. Where VLANs or subnets of different places share a name, a choice of them says where each is, such as Default (Annex). The setup guide's VLANs and subnets are those of the site being set up, no longer every site's
- A service's kind can be a business app, under a Business heading: ERP, CRM, accounting, payroll and HR, point of sale, online store, inventory and assets, project management, help desk, office and productivity, print server (Printing before, moved from Apps), video meetings, and scheduling and booking. A Homepage import recognizes apps such as Odoo, SuiteCRM, Akaunting, Snipe-IT, Zammad, Jitsi and PaperCut
- Set up a site is in the sidebar, below All records, so the site setup guide opens without going through New
- A service's Runs on can be Cloud service, for one that isn't on your premises, such as Microsoft 365 or a hosted website: it is first in the list, before your own servers, VMs and containers
- In the setup guide's Buildings and rooms, each place's name and kind can be changed in its row: type over the name, or choose Building or Room beside it. A room made a building moves up to the site, where buildings go, and a building made a room keeps its place with its rooms moving out beside it
- A service's kind has many more choices, under headings: Network (DHCP, DNS, dynamic DNS, ad blocking, VPN, reverse proxy, load balancer, routing and firewall, tunnel, network controller, time), Security and identity (directory, single sign-on, password manager, certificate authority, security monitoring), Operations (monitoring, logging, backup, container management, code hosting, CI/CD, image registry, automation, message broker), Storage and data, and Apps (dashboard, chat, wiki, downloads, photos, home automation, cameras, phone system, remote access, AI, game server and more). A Homepage import recognizes the apps behind them, such as Kea, Authentik, Vaultwarden, Portainer and Gitea
- The dependency diagram in a record's Relationships tab folds: the − on a record hides what hangs from it and draws the rest again, a +N in its place saying how many it hides, and Collapse all shows only the records next to this one. The folds last while the record is open
- Cables count as dependencies: a device needs the network gear it is cabled to (through any patch panels), and gear the gear nearer the internet, so a switch's What breaks lists everything plugged into it and all that runs on those, and a maintenance window on it lists them under Also goes down. A UPS or PDU cabled to the network is managed over it and takes nothing down with the switch. A device's Relationships tab lists what it is cabled to, read-only, under Cabled to
- Help, from the ? button at the foot of the sidebar or the ? key: a window like Settings that explains how records connect (places, links and cables), the difference between a link and a cable, which links carry a dependency, how What breaks is worked out, networks, power, records and the keyboard
- The setup guide's Cables step draws the network diagram below the cables once there are any, and draws it again as each cable is added or deleted
- Cables in the setup guide are labeled by the network they are on: a cable added in the Cables step without a label gets one such as 20-03 (the third on VLAN 20, or on a subnet like 192.168.20.0/24 with no VLAN), UP-01 for an uplink between network gear and WAN-01 from the modem. Suggest cables fills the labels in, and Label the unlabeled cables labels the ones that have none
- A switch, router or firewall's number of ports, optional, can be set in the setup guide's Network gear step as well as its form, and a device cabled as a whole takes no more cables than its ports: its Cabling tab shows how many are cabled, a full one isn't offered for another cable, and Suggest cables stops at it
- Switches, routers, firewalls and gateway modems record the VLANs and subnets they carry, in their Networks section and in the setup guide's Network gear step, and a VLAN or subnet the gear it is carried by. A switch's dependency view lists the networks it takes down, and Suggest cables plugs a device into a switch that carries its subnet
- The setup guide's Cables step has Suggest cables: the cabling worked out from the gear and where each piece is (the modem to the router or firewall, that to the core switch, other switches to the core, MoCA pairs and wireless bridges, and every other device to its nearest switch), each cable with why, to check, change or untick before they are added
- IP phones are a kind of hardware, with who uses each one and its extension, and are offered in the setup guide's Endpoints step
- IP cameras are a kind of hardware, with their firmware and power draw, and are offered in the setup guide's Endpoints step
- Import services from a Homepage (gethomepage.dev) dashboard: upload its services.yaml, and docker.yaml if it has one, from Services in the sidebar or the setup guide's Services step. Each service is matched to the container, VM, LXC or server it runs on from its Docker server and container, Proxmox node and ID, and addresses; the review shows why, marks the ones to check or choose, and lets you change anything before importing. API keys and passwords in the file are never read
- Operating system fields (virtual machines, containers, servers, NAS, workstations) list known operating systems as you type, from Ubuntu and Debian to Windows Server, TrueNAS and pfSense: click one, or pick it with the arrow keys and Enter, to fill it in, or keep what you typed as a custom name
- A server or a NAS (TrueNAS SCALE, Unraid) can be marked Runs a hypervisor, in its form and in the setup guide's Servers and storage step: that adds the hypervisor running on it, with its platform and management IP, and the server's IP address becomes its BMC IP. Unticking it deletes the hypervisor, asked first, unless virtual machines run on it
- The setup guide has a UPSes step of its own after Endpoints, with each UPS's capacity and runtime and the equipment it powers, ticked from the site's network gear, servers, storage and endpoints. A UPS's record has the same Powers section
- Wireless networks: record each Wi-Fi network with its security, bands, hidden or not, VLAN and subnet, and tick the access points, extenders, bridges and Wi-Fi routers that broadcast it, from either record or from the setup guide, which has a Wireless networks step before Network gear
- Network gear can be a Wireless extender, also offered in the setup guide's Network gear step
- Network gear can be a MoCA adapter, for the network carried over coaxial cable, also offered in the setup guide's Network gear step. In the setup guide a pair is one row, with a place for each end (Where, and Other end at, which adds the other adapter there); each adapter is its own record, so each end can be powered by its own UPS. The pair works like one cable: a trace, the Neighborhood and the network diagram go from the device at one end over the coax to the device at the other, a cable to either adapter is labeled by the far device's network, and Suggest cables plugs the near adapter into a switch and what is in the far one's room into it
- Wireless bridges: network gear of the kind Wireless bridge, each end its own record with its own location and IP address, linked to the bridge at the other end from either one (and in the setup guide's Network gear step). The network diagram draws the link as a dotted line, and an internet connection as a thick one
- In the site setup guide, Buildings and rooms is a tree of the site: add a building or room right where it goes, saved as you type each name, and drag one onto another (or use the arrow keys on its handle) to move it a level. Deleting a building there takes the rooms in it too, after asking, and Undo brings them all back
- The setup wizard and the site setup guide have a light and dark button, and new installs and new accounts start in the dark theme
- Each step of the site setup guide has a What goes here button that explains what belongs in it, what belongs in another step, and why, such as a Usenet provider being a vendor with a contract while SABnzbd is a service
- The site setup guide's last page offers to start the site's runbook: a draft knowledge base document, attached to the site, that links to everything the guide recorded and has headings to fill in for who to call, what to check first and how to recover
- A guide that documents a site step by step, from the site out to the endpoints: its rooms, racks, vendors, VLANs, subnets, network gear and where the internet comes in, servers, hypervisors, virtual machines, services, endpoints and the cables between them. Each step lists what is recorded as rows that are changed in place and deleted with a ×, each change saved as it is made, and a blank row at the end adds the next one when a name is typed and Enter is pressed, or when moving on with something typed in it. A row once added folds to one line with its name and what it holds, and opens again to be changed, so all the endpoints or all the services go in one after another. A new install goes into it straight after creating the admin account, starting with a page that says what it covers. It has the screen to itself, with no sidebar, search or New menu, until it is done or Exit setup is chosen; later it opens from Set up a site in the sidebar, below All records, from the foot of the New record window, and from the empty dashboard
- A device can be cabled to another without recording its ports: in its Cabling tab (Ports before), Connect a cable offers other devices as a whole, and the ports of devices that have them recorded. Record each port, a switch at the top of the Cabling tab, turns on ports to name and cable one by one, as before. A device that already has ports keeps them recorded
- An admin can change the order of the sidebar in Settings > Modules: drag its groups, and the modules within each group, by their handles, or move them with the arrow keys. Put the default order back undoes it
- A setting in Settings > Appearance to show a record one section at a time, as before, instead of all its sections on one page
- A beta channel: `IMAGE_TAG=beta` runs previews of the next release, numbered like `1.4.0-beta.1`, while `latest` stays on stable
- The dependency view in a record's Relationships tab can be shown as a diagram: what it needs above the record, what breaks if it goes down below it, a row for each step away. It opens as the diagram; List and Diagram switch between the two, and the choice is remembered in the browser
- Diagrams open with all of them showing and can be zoomed, with −, Fit and + or with Ctrl or ⌘ and the scroll wheel (a trackpad's pinch), and dragged around when zoomed in: the dependency diagram, the Neighborhood tab and the network diagram

### Changed
- Internet connections are no longer networks of their own: each one becomes part of the modem, router or firewall it came in at, with its circuit, speeds, addresses, ISP, notes, tags, links, files and secrets, and the old record goes to Recently deleted. One that came in at nothing, or at a device that already had a line, becomes a modem of its own with all it had. A Provider typed as text moves to the notes, and Bandwidth text is read into the download and upload speeds where it can be, the rest kept in the notes. A subnet's or VLAN's Network is a local network or a VPN
- A choice of record that can be of several kinds, such as a service's Runs on or an IP address's Assigned to, lists them under a heading for each kind (Servers, Network gear, Virtual machines, LXC containers, Containers and so on) instead of one long list, in the form, the Overview and the setup guide
- An address field (a service's Address, a VM's Management, a vendor's Website) takes a bare IP address or hostname, with a port and a path if any, such as 192.168.1.1 for DHCP on the router, as well as a full address with https:// or another scheme. Only web addresses become links
- Choosing a record for a link, a rack mount or a maintenance window's impact is typed in the field itself: the records that match drop down under it as you type, picked with a click or the arrow keys and Enter, instead of the search window opening over the record
- New opens a New record window instead of a menu: type to find the kind of record (a switch, a VM, a domain, and the kinds a type comes in, such as Switch or Mini PC) or choose it from the list, then the form walks through a step at a time (Basics, each group of fields, each section, Notes) with Back, Next and Create on every step. New buttons on a record open it at Basics with the kind settled
- The lines in the network diagram, the Neighborhood and the dependency diagram are easier to point at: each reacts to the pointer within 8 px either side, at any zoom, so a cable's ports and VLANs show without having to land on a thin line
- The dependency diagram has a dashed line through the record dividing What it needs from What breaks if this goes down, and the two names stay beside it, readable and in sight, however far it is zoomed or scrolled
- A record's Relationships tab keeps the form for a new link folded behind an Add link button, with Cancel to fold it away again
- In the setup guide's Cables step, a folded cable reads as its label, then its two ends (1-01 AirPort-Kepler → LAN Switch), in label order, instead of repeating the ends twice
- A cable in the setup guide's Cables step can be moved: either end is a choice in its row, offering the free ports and devices and its own, and the cable keeps its label, color and length
- Choosing a cable's ends, in the setup guide's Cables step, Suggest cables and a device's Cabling tab, lists the devices grouped by kind (modems, routers, firewalls, switches and so on, then servers and endpoints), and then each device with its ports recorded
- In the setup guide's Network gear, Servers and storage, and Endpoints steps, the rows are grouped under a heading for each kind: modems, routers, firewalls, switches, access points and so on
- Devices and machines on the network (servers, network gear, firewalls, access points, UPSes, NAS, workstations, printers, IP phones, IP cameras, hypervisors, virtual machines and LXC containers) call their name Name or hostname, in their form, the setup guide, import and history
- In the site setup guide, Vendors is the last step of Place instead of the first of Network
- A hypervisor given the IP address recorded on the server it runs on takes it, with a message saying it moved, instead of refusing it. The setup guide's Servers and storage and Hypervisors help explains which address goes where (the management address on the hypervisor, the iDRAC, iLO or IPMI address on the server), and the Hypervisors step's column is now Management IP
- In the site setup guide, each place in a Where choice says what it is: Hyprlab (site), Garage (building), Main House › Basement (room)
- In the dark theme, messages such as Deleted with Undo are a dark pill with light text, and errors a dark red one, instead of a light pill the yellow Undo was hard to read on
- Once a subnet's range is typed, its gateway is filled in with the first address and its DHCP range with the upper half of the subnet, unless they were typed by hand
- A subnet's range is typed as its network address with the subnet mask chosen beside it (/24 · 255.255.255.0 · 254 hosts), and its DHCP range as a first and a last address in two boxes, in its record and in the setup guide
- The chosen option of a segmented control (Dynamic or Static, a theme, a user's role, List or Diagram) is shown in the yellow accent
- Phone numbers are kept as typed and no longer checked, so a vanity number such as 1-833-VERIZON or a note saves. One that can be dialed is still a link, its letters dialed as their keypad digits
- A new app icon: the server unit now shades from light to dark, and the bolt from yellow to orange. It is the mark on every page, the browser tab's icon and the icon a phone's home screen shows
- A record shows all of its sections (Overview, Relationships, History and the rest) one after another instead of one tab at a time. A list of them down its left side marks the one being read as it scrolls, and choosing one scrolls there smoothly. Back, Forward and the record's actions sit above the list, and the close button on its own at the top right. The record is wider by as much as the list, so its content has the same room as before. On a screen 900 pixels wide or less the list is a row under the header that stays in view while the record scrolls, and ↑ and ↓ move through the list where ← and → moved along the tabs
- The New button offers every kind of record from every enabled module, on every page, in the sidebar's order. It used to offer only the kinds of the module being viewed
- A tower server has no Rack position section in its form or Overview
- Deleting a record asks first, in a dialog, and then offers Undo as before
- Removing a link between two records asks first, in a dialog, and so do detaching a document and taking a record off a maintenance window or change. Undo still follows

## [1.3.0] — 2026-09-28

### Added
- Import services from a Homepage (gethomepage.dev) dashboard: upload its services.yaml, and docker.yaml if it has one, from Services in the sidebar or the setup guide's Services step. Each service is matched to the container, VM, LXC or server it runs on from its Docker server and container, Proxmox node and ID, and addresses; the review shows why, marks the ones to check or choose, and lets you change anything before importing. API keys and passwords in the file are never read
- A location, a piece of hardware, or a VM or LXC container can be changed into another kind after it is saved, under Type in its Overview: a room into a building, a server into a NAS, a VM into an LXC container. It keeps its links, files and history
- Pictures on records: a featured image in a place of its own at the top of a record's Overview, added, replaced or removed there, and shown on the record's card in card view. The record's attached images show below it as a strip, and any picture opens a viewer that moves through them with the arrow keys or a swipe

### Changed
- In the site setup guide, Vendors is the last step of Place instead of the first of Network
- In the light theme, the chosen row in the sidebar, settings and search is a darker grey instead of yellow, keeping its yellow edge
- The dark theme is lighter: charcoal backgrounds instead of near-black, with brighter borders and secondary text, so it is easier to read
- A record is edited where it is shown, instead of in a form: in its Overview, an editor changes a field in place, and it is saved on leaving the field, on Enter, or on closing the record. A change that can't be saved says why under the field and keeps the record open until it is fixed or closed again. Notes and other long text show formatted until their Edit button. New records are still made in the form
- The dependency view in the Relationships tab marks each record with what it is: a virtual machine, a server, a service and so on. The API's dependency tree gives it as `type_label`
- Deleting a record opened from another record goes back to that record, with Undo in the toast

### Fixed
- The Deleted toast, with its Undo, shows after deleting a record; it closed along with the record

## [1.2.0] — 2026-09-28

### Added
- Import services from a Homepage (gethomepage.dev) dashboard: upload its services.yaml, and docker.yaml if it has one, from Services in the sidebar or the setup guide's Services step. Each service is matched to the container, VM, LXC or server it runs on from its Docker server and container, Proxmox node and ID, and addresses; the review shows why, marks the ones to check or choose, and lets you change anything before importing. API keys and passwords in the file are never read
- Headings in documents get anchors, and a page with three or more headings opens with a contents list linking to them
- A fenced code block that names its language (bash, PowerShell, Python and the rest) is colored for it, with the language named above the block
- Task lists: `- [ ]` and `- [x]` items show as checkboxes
- An admin can set when a record was created, through the API, to keep the date a document was first written elsewhere; a record's header shows it
- A document can be a page of another, in an order: the parent lists its pages, and each page shows its path and links to the pages before and after it. A sidebar filter shows the top-level pages only
- A document's Linked from tab lists the documents that link to it
- Search finds a record by the words in its attached text files and PDFs, and by their names
- A document can be restricted to editors and admins, or to admins and the people with access to secrets; everyone else never sees it, in lists, search, links, exports or the API
- The API finds a record by its slug (`GET /api/entities/by-slug/<slug>`, or `?slug=` on the list) and creates or updates one by slug (`POST /api/entities/by-slug/<slug>`), so an import can run again without making copies

### Changed
- In the site setup guide, Vendors is the last step of Place instead of the first of Network
- Back and Forward work in a record: following a link to another record, a page's Next, or j and k adds a step that the browser's Back and Forward, and the ‹ › buttons in the record's bar, walk through. Back from the first record closes it, and closing it leaves the browser's history as it was
- A record's notes come first in its Overview, above its fields
- A record's close button is on the right of its bar, with Back, Forward and its actions on the left
- A document's headings keep their levels: # and ## are no longer shown the same size as ###
- Table cells keep their colspan and rowspan
- There is no beta channel: every release goes to `latest`, and `IMAGE_TAG` takes `latest` or a version to pin

## [1.1.0] — 2026-09-28

### Changed
- In the site setup guide, Vendors is the last step of Place instead of the first of Network
- Windows such as the record form and Settings, and a record's sheet, no longer close on a click beside them; they close with their close button or Escape, so a form half filled in isn't lost
- A record's sheet slides back down when it closes, the way it came in
- Every field in the record form has an info button beside its label that says what the field is for, tags, slug and codes included, instead of hints under some of them
- A site's address is a field each: street, city, state or region, postal code and country. An address written before is kept in Street address

## [1.0.0] — 2026-09-28

### Added
- Import services from a Homepage (gethomepage.dev) dashboard: upload its services.yaml, and docker.yaml if it has one, from Services in the sidebar or the setup guide's Services step. Each service is matched to the container, VM, LXC or server it runs on from its Docker server and container, Proxmox node and ID, and addresses; the review shows why, marks the ones to check or choose, and lets you change anything before importing. API keys and passwords in the file are never read
- Records of every kind share one interface: cards or a list with filters and live counts in the sidebar, a detail sheet with Overview, Relationships, Documents, Attachments and History tabs, and one form
- Locations: sites, buildings, rooms, racks and shelves, with breadcrumbs on everything that has a place
- Rack elevations show what occupies each unit on the front and rear, and flag overlaps and anything that no longer fits; a sidebar filter lists the racks with conflicts
- The form of anything that goes in a rack has its rack position: the rack, the lowest unit, the height and the face
- Hardware: servers, network gear, firewalls, access points, UPSes, NAS, workstations, printers and peripherals, with make, model, serial, asset tag, purchase, warranty, specs and a lifecycle status from ordered to disposed
- Sidebar filters list hardware whose warranty ends soon or is over
- A module that needs another is off while that one is, and Settings > Modules says why
- Virtual: clusters, hypervisors, virtual machines, LXC containers, Docker hosts, compose stacks and containers, with resources, operating system, and what each runs on
- What something runs on, chosen in its form, is also a link, so the dependency view reaches from a server down to the containers on it
- A hypervisor's Guests tab, and a cluster's, weigh the vCPUs and memory given to running guests against the hardware; the dashboard shows each hypervisor's memory
- Buttons in a hypervisor's or Docker host's tabs open the form for a new VM, container or stack with its host filled in
- Network: networks, VLANs, subnets, IP addresses and domains
- A device's or a VM's IP addresses are typed into its own form, and each becomes an IP address record in its subnet
- A subnet's Addresses tab shows every address as used, reserved, held for DHCP or free, and a free one can be recorded from there
- Devices have ports, set with their speed, PoE and VLANs, cabled to other devices' ports; a cable path is traced through patch panels to the far end
- Domains hold DNS records written down by hand, linked to the devices their addresses belong to; the palette finds DNS names and MAC addresses
- Sidebar filters list IP addresses with no device and domains due for renewal, and a dashboard card shows how full each subnet is
- Services: what people use, with its address, ports, users, importance, what it runs on and its domain; the dependency view of a server or a domain lists the services that go with it
- A dashboard card lists the services marked high or critical and any that are degraded or down
- Software: titles and where each is installed, at which version; installations behind the current version are marked
- Licenses count the seats in use against the seats owned, and sidebar filters list licenses over their seats or due for renewal
- Contacts and vendors: vendors with support and account numbers, the people there, and contracts with their term, notice period and cost
- Hardware, software, services, networks and domains name their supplier and the contract that covers them in their form
- Phone numbers and email addresses are links
- Certificates: TLS certificates with the names they cover, issuer, dates, key and fingerprint, and the services they secure; the dependency view of a certificate lists what breaks when it expires
- A certificate's Check tab reads it from PEM text, or from the server that serves it; given an address, the app checks it once a day and takes in a renewed certificate by itself
- Certificates are reminded of before they expire; one that renews by itself only once its renewal is plainly late. Sidebar filters list certificates expiring soon and those whose check failed
- Backup jobs: what each backs up, where it saves to, its schedule, retention and restore tests, and a status that follows its runs, from Succeeding to Failing or Overdue
- Backup scripts report each run with an API token, and the Runs tab shows the command to use; runs can be recorded by hand too
- What a job backs up has a Backups tab, and a dashboard card lists the backup jobs failing or overdue
- Maintenance windows: start and end, expected impact, who does it, whether users were told, and a plan; the Impact tab lists what a window affects and everything that goes down with it
- A change log: changes with when, what kind, who, what and why, and the window they were part of. Every record has a Changes tab with its changes and maintenance, and buttons to record a change or plan maintenance for it
- A dashboard card lists the maintenance of the next 30 days, marking what is under way, and the changes of the past week; sidebar filters list maintenance coming up and under way, recent changes, and changes that failed or were rolled back
- A network diagram draws every cabled device and the cables between them, traced through patch panels, from the internet side down; hovering a link shows its ports and VLANs
- Every record with links or cables has a Neighborhood tab drawing what it is linked to and what is linked to it
- Print labels, in any list's export menu, prints a label for each record listed: a QR code that opens it, its name, kind, asset tag or serial, and where it is. Avery 5160 and L7160 sheets and 62 × 29 mm label printer labels
- Settings > Admin sets the instance's time zone, in which times are typed and shown; it starts as the `TZ` environment variable, or UTC
- A secrets vault: passwords, API keys, SSH keys and license keys in a Secrets tab on any record, encrypted with a key kept outside the database, shown or copied on request, each time written to the history
- Admins always see secrets; viewers and editors see them when an admin gives them access in Settings > Admin. Settings > Secrets says where the key is and who revealed what lately
- `flask secrets status` and `flask secrets new-key`; `flask create-user --secrets`
- The dashboard's Coming up card lists the soonest warranties, license renewals, contract ends, domain renewals and UPS battery dates near their date, with a link to all of them, and the sidebar counts them
- Settings > Admin sets how many days ahead and behind reminders reach, 90 by default; the sidebar filters for things ending soon follow it
- Any list exports as CSV, as it is filtered and searched
- Editors import records from a CSV file: match the columns to fields, check what the import will do without saving anything, then import; rows with a problem are left out and said why
- Settings > Admin and `flask export` export the whole instance as JSON, without password hashes, secret values or token hashes
- Settings > Backups: make a backup, have one made every day (the newest seven kept), download, delete with Undo, upload one, see what it holds, and restore it; what was there is saved first, so a restore can be undone
- Settings > Secrets downloads the secrets key to keep apart from the backups, and puts one back after moving to a new server
- `flask restore`, and `BACKUP_DIR` to keep backups on another disk
- Changing a password signs the account out everywhere else
- API tokens: each account makes its own in Settings > API tokens, to use the JSON API from scripts; a token can be limited to reading, never reveals a secret, and is revoked at once
- A knowledge base of Markdown documents that attach to any record and link to records with [[slug]]
- Typed links between records in both directions, and a view of what breaks if a record goes down
- Files attached to any record, included in every backup
- Tags shared by every module, custom fields an admin adds to any kind of record, and a history of every change
- `flask seed-demo`, or Load a demo homelab on an empty dashboard, fills a new instance with a small homelab to try the app on
- Settings has a Modules section to turn modules on and off (a module that is off keeps its records) and a Custom fields section
- Deleting a record can be undone, and deleted records stay under Recently deleted until they are purged
- The dashboard counts what is documented, shows what changed lately, and how full each rack is
- Accounts have a role: viewers read everything, editors also change the documentation, admins also manage users and the instance. Admins pick the role per user and the role new accounts start with

### Changed
- In the site setup guide, Vendors is the last step of Place instead of the first of Network
- Hyprvolt is released under the MIT License
- Secondary text and the red of errors and alerts have more contrast, meeting WCAG AA in both themes, and links and small buttons are easier to tap on a touch screen
- The app icon is Hyprvolt's own, in the sidebar, on the sign-in page and as the browser tab's icon
- Documentation belongs to the instance rather than to the account that wrote it; deleting an account keeps it
- Sign-up is off on a fresh install

## [0.1.0] — 2026-09-25

### Added
- Import services from a Homepage (gethomepage.dev) dashboard: upload its services.yaml, and docker.yaml if it has one, from Services in the sidebar or the setup guide's Services step. Each service is matched to the container, VM, LXC or server it runs on from its Docker server and container, Proxmox node and ID, and addresses; the review shows why, marks the ones to check or choose, and lets you change anything before importing. API keys and passwords in the file are never read
- The first version, started from the Hyprlab Flask template
