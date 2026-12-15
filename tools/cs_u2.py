"""Unit 2: Computer Networks (108)."""
from cslib import mcq, typed, review, table_html

C = 108


def pick(text, right, wrong, sol, tag):
    return dict(text=text, right=right, wrong=[(w, tag) for w in wrong], sol=sol)


mcq('CS08-evolution', C, 'Evolution of networking', 'evolution', 1, [
    pick('Which was the first network, started in 1969 by the US Department of Defense?', 'ARPANET', ['NSFNET', 'Internet', 'Intranet'], 'ARPANET (Advanced Research Projects Agency Network) came first, in 1969. NSFNET followed in the 1980s and the two grew into the Internet.', 'History of networks'),
    pick('Which network, started by the National Science Foundation, was meant for academic research and was faster than ARPANET?', 'NSFNET', ['ARPANET', 'Interspace', 'Ethernet'], 'NSFNET was the high-capacity research network of the 1980s that later joined with others to form the Internet.', 'History of networks'),
    pick('What is the Internet?', 'A worldwide network of computer networks', ['A single very large computer', 'A network owned by one company', 'Another name for the World Wide Web'], 'The Internet is a network of networks. The World Wide Web is one service that runs on it.', 'Internet and WWW confused'),
    pick('Which is NOT an advantage of a computer network?', 'Every computer becomes safe from viruses', ['Printers and files can be shared', 'People can communicate quickly', 'Data can be kept in one central place'], 'Networks share resources and data and speed up communication. They increase, not remove, the risk from viruses.', 'Advantages of networking')],
    hints=['Order in time: ARPANET, then NSFNET, then the Internet.'])

mcq('CS08-switching', C, 'Switching techniques', 'switching', 2, [
    pick('In which switching technique is a dedicated path set up between sender and receiver before any data moves?', 'Circuit switching', ['Packet switching', 'Message switching', 'Data switching'], 'Circuit switching reserves a complete path first, as in a traditional telephone call.', 'Circuit and packet switching confused'),
    pick('In which switching technique is data cut into small fixed-size units that may travel by different routes?', 'Packet switching', ['Circuit switching', 'Line switching', 'Path switching'], 'Packet switching breaks data into packets. Each packet can take its own route and they are put back in order at the destination.', 'Circuit and packet switching confused'),
    pick('Which technique does the Internet use to carry data?', 'Packet switching', ['Circuit switching', 'Manual switching', 'No switching is needed'], 'The Internet is a packet-switched network.', 'Circuit and packet switching confused'),
    pick('Which is true of circuit switching?', 'The path stays reserved for the whole call, even during silence', ['Packets may arrive out of order', 'No path is set up in advance', 'Many users share the same path at the same moment'], 'The dedicated path is held until the call ends, so capacity is wasted when nothing is being sent.', 'Circuit and packet switching confused')],
    hints=['Circuit = one reserved road. Packet = many parcels on shared roads.'])

mcq('CS08-terms', C, 'Data communication terms', 'terms', 2, [
    pick('Which unit measures data transfer rate?', 'bps (bits per second)', ['Hz (hertz)', 'm/s (metres per second)', 'bytes'], 'Data transfer rate is measured in bits per second: bps, kbps, Mbps, Gbps. Hertz measures bandwidth of an analog signal.', 'Bandwidth and data rate units'),
    pick('Which list is in increasing order of speed?', 'bps, kbps, Mbps, Gbps', ['Gbps, Mbps, kbps, bps', 'kbps, bps, Mbps, Gbps', 'bps, Mbps, kbps, Gbps'], 'kilo (thousand), mega (million), giga (billion) bits per second.', 'Bandwidth and data rate units'),
    pick('What is the sender, in data communication?', 'The device that starts the message', ['The path the message travels on', 'The set of rules for communication', 'The device that receives the message'], 'The five parts are sender, receiver, message, medium and protocol.', 'Parts of data communication'),
    pick('What is a protocol?', 'A set of rules that devices follow to communicate', ['A cable that joins two computers', 'A device that boosts signals', 'The speed of a connection'], 'A protocol is the agreed set of rules for communication, such as TCP/IP or HTTP.', 'Parts of data communication')],
    hints=['Rate is bits per second. Bandwidth of a channel is in hertz.'])

mcq('CS08-address', C, 'IP and MAC addresses', 'address', 2, [
    pick('Which address is fixed on the network card by its manufacturer?', 'MAC address', ['IP address', 'URL', 'Domain name'], 'A MAC address is the 6-byte physical address of a network card. An IP address is assigned by the network and can change.', 'IP and MAC addresses confused'),
    pick('Which of these is a valid IPv4 address?', '<code>192.168.1.25</code>', ['<code>192.168.1.300</code>', '<code>00:1A:2B:3C:4D:5E</code>', '<code>www.cbse.gov.in</code>'], 'An IPv4 address has four numbers from 0 to 255 separated by dots. 300 is out of range; the colon form is a MAC address.', 'IP address format'),
    pick('Which of these is a MAC address?', '<code>00:1A:2B:3C:4D:5E</code>', ['<code>10.0.0.5</code>', '<code>http://abc.in</code>', '<code>255.255.255.0</code>'], 'A MAC address is six pairs of hexadecimal digits separated by colons.', 'IP and MAC addresses confused'),
    pick('How many bits long is an IPv4 address?', '32 bits', ['48 bits', '64 bits', '128 bits'], 'IPv4 is 32 bits (four 8-bit numbers). A MAC address is 48 bits and IPv6 is 128 bits.', 'IP address format')],
    hints=['MAC = physical, fixed, hexadecimal with colons. IP = logical, can change, numbers with dots.'])

mcq('CS08-wired', C, 'Wired media', 'wired', 2, [
    pick('Which cable carries data as light and is the fastest over long distances?', 'Optical fibre cable', ['Twisted pair cable', 'Coaxial cable', 'Telephone wire'], 'Optical fibre carries light pulses: very high speed, long distance, no electrical interference. It is the costliest to install.', 'Choice of wired medium'),
    pick('Which cable is the cheapest and most common for a LAN inside one office floor?', 'Twisted pair (Ethernet) cable', ['Optical fibre cable', 'Coaxial cable', 'Satellite link'], 'Twisted pair (UTP) is cheap and easy to install, and suits distances up to about 100 m.', 'Choice of wired medium'),
    pick('Which cable has a central copper wire, an insulating layer and a wire mesh shield, and is used for cable TV?', 'Coaxial cable', ['Twisted pair cable', 'Optical fibre cable', 'Ethernet cable'], 'Coaxial cable has a solid core surrounded by insulation and a braided shield.', 'Choice of wired medium'),
    pick('Which medium is NOT affected by electromagnetic interference?', 'Optical fibre cable', ['Twisted pair cable', 'Coaxial cable', 'Radio waves'], 'Fibre carries light, not electricity, so electrical noise does not disturb it.', 'Choice of wired medium'),
    pick('Two office blocks 2 km apart need a very fast wired link. Which cable is best?', 'Optical fibre cable', ['Twisted pair cable', 'Coaxial cable', 'USB cable'], 'For high speed over kilometres, optical fibre is the right choice.', 'Choice of wired medium')],
    hints=['Twisted pair: cheap, short. Coaxial: cable TV. Fibre: light, fast, long, costly.'])

mcq('CS08-wireless', C, 'Wireless media', 'wireless', 2, [
    pick('Which wireless medium does a TV remote control use?', 'Infrared waves', ['Radio waves', 'Microwaves', 'Satellite link'], 'Infrared works over short distances in a straight line and cannot pass through walls.', 'Choice of wireless medium'),
    pick('Which wireless medium can pass through walls and is used for FM radio and Wi-Fi?', 'Radio waves', ['Infrared waves', 'Laser', 'Optical fibre'], 'Radio waves spread in all directions and pass through walls.', 'Choice of wireless medium'),
    pick('Which link is best for connecting offices in two different countries without laying cable?', 'Satellite link', ['Infrared waves', 'Bluetooth', 'Twisted pair cable'], 'Satellites cover very large distances, including across oceans.', 'Choice of wireless medium'),
    pick('Which medium needs the two towers to be in line of sight of each other?', 'Microwaves', ['Radio waves', 'Twisted pair cable', 'Coaxial cable'], 'Microwaves travel in straight lines, so the sending and receiving antennas must face each other.', 'Choice of wireless medium'),
    pick('A hilly area where cables cannot be laid needs a link between two towns 40 km apart. Which is the most economical choice?', 'Microwave or radio link', ['Optical fibre cable', 'Infrared waves', 'Twisted pair cable'], 'Where cabling is hard, a radio or microwave link avoids digging through hills.', 'Choice of wireless medium')],
    hints=['Infrared: remote, short. Radio: through walls. Microwave: line of sight. Satellite: very far.'])

_DEV = [('converts digital signals to analog and back, so data can travel on telephone lines', 'Modem'), ('amplifies a weak signal so that it can travel further', 'Repeater'), ('connects computers in a LAN and sends each message only to the computer it is meant for', 'Switch'),
        ('connects different networks and chooses the best path for data', 'Router'), ('connects two networks that use different protocols', 'Gateway'), ('connects computers in a LAN but sends every message to all of them', 'Hub')]
_DN = [d[1] for d in _DEV]
mcq('CS08-devices', C, 'Network devices', 'devices', 2, [
    pick('Which device %s?' % what, name, [x for x in _DN if x != name][i % 3:i % 3 + 3], '%s: it %s.' % (name, what), 'Network devices confused') for i, (what, name) in enumerate(_DEV)],
    hints=['Repeater regenerates. Hub broadcasts. Switch sends to one. Router joins networks. Gateway joins different protocols.'])

typed('CS08-devices-name', C, 'Network devices', 'devices', 3, [
    dict(text='Name the device that %s.' % what, answer=name, alts=[name + 's', 'a ' + name, 'the ' + name], traps=[(x, 'Network devices confused') for x in _DN if x != name], sol='%s: it %s.' % (name, what), note='Type the name of the device in one word.', err='Network devices confused') for what, name in _DEV] + [
    dict(text='Name the connector used at the ends of an Ethernet (twisted pair) cable.', answer='RJ45', alts=['RJ-45', 'RJ 45', 'RJ45 connector'], sol='RJ45 (Registered Jack 45) is the 8-pin plug on Ethernet cables.', note='Type the name of the connector.', err='Network hardware recall')],
    hints=['Think about what the device does with the data it receives.'])

mcq('CS08-compare', C, 'Hub, switch, router', 'device-compare', 3, [
    pick('What is the main difference between a hub and a switch?', 'A hub sends data to every port; a switch sends it only to the destination port', ['A hub is wireless and a switch is wired', 'A switch joins different networks and a hub does not', 'A hub is faster than a switch'], 'A switch learns the MAC address on each port and forwards data only where it is needed, so there are fewer collisions.', 'Hub and switch confused'),
    pick('An office wants to connect its LAN to the Internet. Which device does it need?', 'Router', ['Hub', 'Repeater', 'Switch'], 'A router connects one network to another, such as a LAN to the Internet.', 'Switch and router confused'),
    pick('A cable run is 150 m long and the signal becomes weak. Which device fixes this?', 'Repeater', ['Gateway', 'Modem', 'Router'], 'A repeater regenerates the signal so it can cover the extra distance.', 'Role of a repeater'),
    pick('Which device works with MAC addresses to deliver data inside a LAN?', 'Switch', ['Router', 'Modem', 'Repeater'], 'A switch uses MAC addresses. A router uses IP addresses.', 'Switch and router confused')],
    hints=['Inside one LAN: hub or switch. Between networks: router. Weak signal: repeater.'])

mcq('CS08-topology', C, 'Network topologies', 'topology', 2, [
    pick('In which topology is every computer joined to one central device?', 'Star', ['Bus', 'Tree', 'Ring'], 'In a star, each node has its own cable to a central hub or switch.', 'Topologies confused'),
    pick('In which topology do all computers share one main cable (the backbone)?', 'Bus', ['Star', 'Tree', 'Mesh'], 'A bus has a single backbone cable with terminators at both ends.', 'Topologies confused'),
    pick('In a star network, one computer\'s cable is cut. What happens?', 'Only that computer goes off the network', ['The whole network stops', 'Half of the network stops', 'The central device fails'], 'Each node has its own cable, so one fault affects one node. If the central device fails, everything stops.', 'Fault effect in a topology'),
    pick('In a bus network, the backbone cable breaks. What happens?', 'The whole network stops working', ['Only the nearest computer is affected', 'Nothing, the data takes another path', 'Only the last computer is affected'], 'All nodes depend on the single backbone, so a break brings the whole network down.', 'Fault effect in a topology'),
    pick('Which topology joins several star networks to a main bus cable?', 'Tree', ['Ring', 'Bus', 'Star'], 'A tree (hierarchical) topology is a combination of star and bus.', 'Topologies confused'),
    pick('Which topology needs the least cable?', 'Bus', ['Star', 'Tree', 'Mesh'], 'A bus uses one shared cable. A star needs a separate cable for every node.', 'Topologies confused')],
    hints=['Star: central device. Bus: one backbone. Tree: stars on a bus.'])

mcq('CS08-types', C, 'Types of networks', 'net-types', 2, [
    pick('A phone connected to wireless earphones by Bluetooth forms which type of network?', 'PAN', ['LAN', 'MAN', 'WAN'], 'A Personal Area Network covers a few metres around one person.', 'PAN, LAN, MAN, WAN confused'),
    pick('The computers in one school computer lab form which type of network?', 'LAN', ['PAN', 'MAN', 'WAN'], 'A Local Area Network covers a room, a building or a campus.', 'PAN, LAN, MAN, WAN confused'),
    pick('A cable TV network across a city is which type of network?', 'MAN', ['LAN', 'PAN', 'WAN'], 'A Metropolitan Area Network covers a city.', 'PAN, LAN, MAN, WAN confused'),
    pick('A bank connects its branches in Chennai, Delhi and London. Which type of network is this?', 'WAN', ['LAN', 'MAN', 'PAN'], 'A Wide Area Network covers countries and continents. The Internet is the largest WAN.', 'PAN, LAN, MAN, WAN confused'),
    pick('Which list is in increasing order of area covered?', 'PAN, LAN, MAN, WAN', ['LAN, PAN, MAN, WAN', 'PAN, MAN, LAN, WAN', 'WAN, MAN, LAN, PAN'], 'Personal, Local, Metropolitan, Wide.', 'PAN, LAN, MAN, WAN confused')],
    hints=['Person, building, city, world.'])

_PR = [('transferring files between two computers', 'FTP'), ('sending e-mail from a mail client to a mail server', 'SMTP'), ('downloading e-mail from the mail server to your computer', 'POP3'), ('loading web pages in a browser', 'HTTP'),
       ('logging in to a remote computer and working on it', 'TELNET'), ('making voice calls over the Internet', 'VoIP'), ('secure online banking in a browser', 'HTTPS')]
_PN = [p[1] for p in _PR]
mcq('CS08-protocols', C, 'Protocols', 'protocols', 2, [
    pick('Which protocol is used for %s?' % what, name, [x for x in _PN if x != name and not (name in ('HTTP', 'HTTPS') and x in ('HTTP', 'HTTPS'))][i % 3:i % 3 + 3], '%s is the protocol for %s.' % (name, what), 'Protocols confused') for i, (what, name) in enumerate(_PR)],
    hints=['FTP: files. SMTP: send mail. POP3: receive mail. HTTP: web pages. TELNET: remote login. VoIP: voice.'])

_FF = [('HTTP', 'HyperText Transfer Protocol', ['Hyper Text Transfer Protocol']), ('FTP', 'File Transfer Protocol', []), ('SMTP', 'Simple Mail Transfer Protocol', []), ('TCP', 'Transmission Control Protocol', []), ('PPP', 'Point to Point Protocol', ['Point-to-Point Protocol']),
       ('URL', 'Uniform Resource Locator', []), ('WWW', 'World Wide Web', []), ('LAN', 'Local Area Network', []), ('MAC', 'Media Access Control', ['Medium Access Control']), ('HTML', 'HyperText Markup Language', ['Hyper Text Markup Language']),
       ('XML', 'eXtensible Markup Language', ['Extensible Markup Language']), ('VoIP', 'Voice over Internet Protocol', []), ('POP', 'Post Office Protocol', []), ('IP', 'Internet Protocol', []), ('WAN', 'Wide Area Network', []), ('MAN', 'Metropolitan Area Network', [])]
typed('CS08-fullforms', C, 'Full forms', 'fullforms', 2, [
    dict(text='Write the full form of <b>%s</b>.' % a, answer=f, alts=alts, sol='%s = %s.' % (a, f), note='Type the full form. Capital letters and extra spaces do not matter.', err='Full form recall') for a, f, alts in _FF],
    hints=['Say each letter aloud and expand it.'])

mcq('CS08-fullforms-pick', C, 'Full forms', 'fullforms', 1, [
    pick('What does <b>SMTP</b> stand for?', 'Simple Mail Transfer Protocol', ['Standard Mail Transfer Protocol', 'Simple Message Transmission Protocol', 'Secure Mail Text Protocol'], 'SMTP = Simple Mail Transfer Protocol.', 'Full form recall'),
    pick('What does <b>URL</b> stand for?', 'Uniform Resource Locator', ['Universal Resource Link', 'Uniform Reference Locator', 'Unique Resource Location'], 'URL = Uniform Resource Locator.', 'Full form recall'),
    pick('What does <b>TCP/IP</b> stand for?', 'Transmission Control Protocol / Internet Protocol', ['Transfer Control Protocol / Internet Protocol', 'Transmission Control Program / Internet Program', 'Transmission Communication Protocol / Internal Protocol'], 'TCP/IP = Transmission Control Protocol / Internet Protocol.', 'Full form recall'),
    pick('What does <b>HTTPS</b> add to HTTP?', 'Secure: the data is encrypted', ['Speed: the data is compressed', 'Server: the data is stored', 'Standard: the data is checked'], 'HTTPS = HyperText Transfer Protocol Secure.', 'Full form recall'),
    pick('What does <b>PAN</b> stand for?', 'Personal Area Network', ['Private Area Network', 'Public Area Network', 'Peripheral Area Network'], 'PAN = Personal Area Network.', 'Full form recall')],
    hints=['Most protocol names end in Protocol.'])

mcq('CS08-web', C, 'Web services', 'web', 2, [
    pick('Which statement about HTML and XML is true?', 'HTML has fixed tags for display; XML lets you make your own tags to describe data', ['XML has fixed tags; HTML lets you make your own tags', 'Both are programming languages', 'HTML stores data and XML displays it'], 'HTML uses predefined tags to show content. XML uses user-defined tags to carry and describe data.', 'HTML and XML confused'),
    pick('What is a web browser?', 'Software that requests and displays web pages', ['A computer that stores websites', 'A protocol for sending files', 'A company that sells domain names'], 'A browser (Chrome, Firefox, Edge) is client software. A web server stores and serves the pages.', 'Browser and server confused'),
    pick('What is web hosting?', 'Renting space on a web server so a website can be reached on the Internet', ['Designing the pages of a website', 'Typing a web address in a browser', 'Sending e-mail through a website'], 'A web host provides the server space and the connection that keep a site online.', 'Web terms confused'),
    pick('What is the difference between a website and a web page?', 'A website is a collection of related web pages', ['A web page is a collection of websites', 'They are the same thing', 'A website can only have one page'], 'A web page is one document. A website is a set of linked pages under one domain.', 'Web terms confused'),
    pick('What is the World Wide Web?', 'A collection of linked documents accessed over the Internet', ['The cables that join countries', 'Another name for the Internet', 'A type of web browser'], 'The WWW is a service on the Internet. The Internet is the network itself.', 'Internet and WWW confused')],
    hints=['Browser asks, server answers. Internet is the roads, the Web is one kind of traffic.'])

_URLS = [('https://www.cbse.gov.in/newsite/syllabus.html', 'https', 'www.cbse.gov.in', 'syllabus.html'), ('http://www.ncert.nic.in/textbook/physics.pdf', 'http', 'www.ncert.nic.in', 'physics.pdf'),
         ('ftp://files.school.edu/notes/unit1.txt', 'ftp', 'files.school.edu', 'unit1.txt'), ('https://mail.example.com/inbox/index.html', 'https', 'mail.example.com', 'index.html')]
typed('CS08-url', C, 'Web services', 'web', 3, [
    dict(text='Type the <b>domain name</b> in this URL:<br><code>%s</code>' % u, answer=d, alts=[d.replace('www.', '')] if d.startswith('www.') else [], traps=[(p, 'Protocol mistaken for the domain name'), (f, 'File name mistaken for the domain name')],
         sol='In <code>%s</code> the protocol is %s, the domain name is <b>%s</b> and the file is %s.' % (u, p, d, f), note='Type only the domain name.', err='Parts of a URL') for u, p, d, f in _URLS] + [
    dict(text='Type the <b>protocol</b> used in this URL:<br><code>%s</code>' % u, answer=p, alts=[p + '://', p + ':'], traps=[(d, 'Domain name mistaken for the protocol')],
         sol='The protocol comes first, before <code>://</code>. Here it is <b>%s</b>.' % p, note='Type only the protocol.', err='Parts of a URL') for u, p, d, f in _URLS[:3]],
    hints=['URL = protocol :// domain name / path / file name.'])

# ----- campus case study, with the answers worked out from the data -----
_CASES = [
    ('Vidya School, Chennai', ['Admin', 'Senior Wing', 'Junior Wing', 'Hostel'], [30, 120, 45, 20], {(0, 1): 50, (0, 2): 70, (0, 3): 60, (1, 2): 40, (1, 3): 150, (2, 3): 80}),
    ('Kalam Institute, Madurai', ['Office', 'Library', 'Lab Block', 'Canteen'], [25, 40, 150, 10], {(0, 1): 45, (0, 2): 60, (0, 3): 30, (1, 2): 170, (1, 3): 75, (2, 3): 55}),
    ('Tara Tech Park, Coimbatore', ['Tower A', 'Tower B', 'Tower C', 'Tower D'], [80, 35, 60, 200], {(0, 1): 65, (0, 2): 130, (0, 3): 40, (1, 2): 50, (1, 3): 90, (2, 3): 70}),
    ('Green Valley Hospital, Salem', ['Reception', 'Records', 'Wards', 'Pharmacy'], [15, 175, 60, 20], {(0, 1): 35, (0, 2): 80, (0, 3): 25, (1, 2): 60, (1, 3): 140, (2, 3): 95})]


def _case(c):
    name, b, n, d = c
    t = '<p><b>%s</b> is setting up a network between four buildings.</p>' % name
    t += table_html(['Building', 'Computers'], list(zip(b, n)))
    t += table_html(['From', 'To', 'Distance (m)'], [(b[i], b[j], m) for (i, j), m in d.items()])
    return t


def _server(c):
    name, b, n, d = c
    best = b[n.index(max(n))]
    return dict(text=_case(c) + '<p>Which building is the best place for the server?</p>', right=best, wrong=[(x, 'Server placement rule') for x in b if x != best],
                sol='Place the server in the building with the most computers, so most traffic stays local. That is <b>%s</b> with %d computers.' % (best, max(n)))


def _repeater(c):
    name, b, n, d = c
    far = [(i, j) for (i, j), m in d.items() if m > 100]
    (i, j) = far[0]
    near = sorted(d.items(), key=lambda kv: kv[1])[:3]
    return dict(text=_case(c) + '<p>Twisted pair cable is used. Between which two buildings is a repeater needed?</p>', right='%s and %s' % (b[i], b[j]),
                wrong=[('%s and %s' % (b[p], b[q]), 'Repeater placement rule') for (p, q), m in near],
                sol='A twisted pair signal weakens after about 100 m. Only the %s to %s run (%d m) is longer than that, so a repeater goes there.' % (b[i], b[j], d[(i, j)]))


mcq('CS08-case-server', C, 'Network design case study', 'case', 3, [_server(c) for c in _CASES], hints=['The server goes where the most computers are.'])
mcq('CS08-case-repeater', C, 'Network design case study', 'case', 3, [_repeater(c) for c in _CASES], hints=['A repeater is needed when a cable run is longer than about 100 m.'], novel=True)
mcq('CS08-case-layout', C, 'Network design case study', 'case', 3, [
    pick('A campus has four buildings, each with many computers. Which device should be installed in EVERY building to connect its computers?', 'Switch (or hub)', ['Modem', 'Gateway', 'Repeater'], 'Each building needs a switch or hub to join its own computers. A repeater is needed only on long cable runs.', 'Device placement in a layout'),
    pick('The buildings of a campus must be joined with the fastest possible wired links. Which medium should be used?', 'Optical fibre cable', ['Twisted pair cable', 'Coaxial cable', 'Infrared'], 'Optical fibre gives the highest speed between buildings.', 'Choice of wired medium'),
    pick('A company in Chennai opens a second office in Delhi and links the two. What type of network is formed between the offices?', 'WAN', ['LAN', 'PAN', 'MAN'], 'Different cities means a Wide Area Network.', 'PAN, LAN, MAN, WAN confused'),
    pick('In a campus layout, all buildings are cabled to the building that has the server. Which topology is this?', 'Star', ['Bus', 'Ring', 'Tree'], 'Every building links to one centre: a star, with the server building at the centre.', 'Topologies confused'),
    pick('The head office wants to hold live video meetings with its branch in another country. Which service is used?', 'Video conferencing over the Internet (VoIP based)', ['E-mail', 'FTP', 'TELNET'], 'Live voice and video over the Internet use VoIP-based conferencing.', 'Protocols confused'),
    pick('A school wants to stop outsiders on the Internet from reaching its internal network. What should it install?', 'Firewall', ['Repeater', 'Hub', 'Modem'], 'A firewall checks traffic entering and leaving the network and blocks what is not allowed.', 'Network security device')],
    hints=['Switch in each building, repeater on runs over 100 m, server where computers are most, fibre for speed.'])

review(C, 'evolution', 'Evolution of networking', 'ARPANET (1969, US defence research) came first. NSFNET (1980s, academic) was faster. Together with other networks they became the Internet: a network of networks.',
       ['ARPANET -> NSFNET -> Internet'], 'Calling the Internet and the World Wide Web the same thing.', 'A before N before I: ARPANET, NSFNET, Internet.')
review(C, 'switching', 'Switching techniques', 'Circuit switching reserves one dedicated path for the whole call. Packet switching cuts data into packets that share the network and may take different routes.',
       ['circuit: telephone call, path reserved', 'packet:  Internet, path shared'], 'Saying the Internet uses circuit switching.', 'Circuit = private taxi for the whole trip. Packet = parcels by courier, each by its own van.')
review(C, 'terms', 'Data communication terms', 'Communication needs a sender, a receiver, a message, a medium and a protocol. Data transfer rate is measured in bits per second.',
       ['bps < kbps < Mbps < Gbps', 'bandwidth of a channel: hertz (Hz)'], 'Giving hertz as the unit of data transfer rate.', 'Rate = bits per second, like speed = km per hour.')
review(C, 'address', 'IP and MAC addresses', 'A MAC address is the fixed physical address of a network card: six hexadecimal pairs. An IP address is a logical address given by the network: four numbers from 0 to 255.',
       ['MAC: 00:1A:2B:3C:4D:5E   (48 bits)', 'IPv4: 192.168.1.25       (32 bits)'], 'Accepting an IP address with a number above 255.', 'MAC = your fingerprint. IP = your seat number today.')
review(C, 'wired', 'Wired media', 'Twisted pair is cheap and used inside buildings up to about 100 m. Coaxial is used for cable TV. Optical fibre carries light: fastest, longest, immune to interference, costliest.',
       ['twisted pair -> LAN, short, cheap', 'coaxial      -> cable TV', 'optical fibre -> backbone, long distance'], 'Choosing twisted pair for links of a kilometre or more.', 'Fibre = light = fastest thing there is.')
review(C, 'wireless', 'Wireless media', 'Infrared is short range and blocked by walls. Radio waves pass through walls. Microwaves need line of sight. Satellites cover countries and oceans.',
       ['infrared  -> TV remote', 'radio     -> Wi-Fi, FM', 'microwave -> tower to tower', 'satellite -> across continents'], 'Choosing infrared for a link between buildings.', 'Remote, Radio, Rooftop towers, Rocket satellite: range grows with each.')
review(C, 'devices', 'Network devices', 'Modem: digital to analog and back. Repeater: regenerates a weak signal. Hub: sends to all ports. Switch: sends to the right port. Router: joins networks. Gateway: joins networks with different protocols.',
       ['modem, RJ45, Ethernet card', 'repeater, hub, switch', 'router, gateway, Wi-Fi card'], 'Mixing up the hub (sends to all) and the switch (sends to one).', 'Hub shouts to the whole class. Switch whispers to one student.')
review(C, 'device-compare', 'Hub, switch, router, repeater', 'Inside one LAN use a switch (or hub). To join a LAN to another network use a router. For a cable longer than about 100 m add a repeater.',
       ['switch -> MAC addresses, inside a LAN', 'router -> IP addresses, between networks'], 'Using a switch to connect a LAN to the Internet.', 'Switch for the room, router for the road.')
review(C, 'topology', 'Network topologies', 'Bus: one backbone cable, cheap, a break stops everything. Star: every node to a central device, one cable fault affects one node. Tree: stars joined on a bus.',
       ['bus  -> least cable', 'star -> easy fault finding', 'tree -> star + bus'], 'Saying a cut cable in a star stops the whole network.', 'Star = wheel with a hub. Break one spoke, the wheel still turns.')
review(C, 'net-types', 'Types of networks', 'PAN: around a person. LAN: a building or campus. MAN: a city. WAN: countries.',
       ['PAN < LAN < MAN < WAN'], 'Calling a link between two cities a MAN.', 'Person, Lab, Metro, World.')
review(C, 'protocols', 'Protocols', 'HTTP: web pages. HTTPS: secure web. FTP: file transfer. SMTP: sending mail. POP3: receiving mail. TELNET: remote login. PPP: direct link between two points. VoIP: voice over the Internet.',
       ['SMTP sends, POP3 receives', 'TCP/IP is the base protocol of the Internet'], 'Swapping SMTP and POP3.', 'S for Send (SMTP), P for Pick up (POP).')
review(C, 'fullforms', 'Full forms', 'Full forms are easy marks. Learn them in groups.',
       ['HTTP, FTP, SMTP, POP, PPP, TCP/IP, VoIP', 'LAN, MAN, WAN, PAN', 'URL, WWW, HTML, XML, MAC'], 'Writing Transfer for Transmission in TCP.', 'TCP Transmits, HTTP and FTP Transfer.')
review(C, 'web', 'Web services', 'The WWW is a set of linked pages on the Internet. A browser requests pages; a web server stores and sends them. A URL has a protocol, a domain name, and a path. HTML displays data with fixed tags; XML describes data with your own tags.',
       ['https://www.cbse.gov.in/newsite/syllabus.html', 'protocol :// domain name / path / file'], 'Giving the protocol or the file name as the domain name.', 'HTML = how it Looks. XML = what it Means.')
review(C, 'case', 'Network design case study', 'The 4 or 5 mark case study uses the same rules every year.',
       ['server   -> building with the MOST computers', 'repeater -> cable run longer than about 100 m', 'switch/hub -> in EVERY building', 'fastest wired medium -> optical fibre', 'cities or countries apart -> WAN'], 'Putting the server in the central or the admin building instead of the one with the most computers.', 'Most computers gets the server. Longest cable gets the repeater.')
