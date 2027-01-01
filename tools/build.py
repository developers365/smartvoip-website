#!/usr/bin/env python3
"""Builds the SITS SmartVoIP website. Edit this file and help.md, then run: python3 tools/build.py
Needs: pip install markdown"""
import hashlib, html, pathlib, re, sys
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = 'https://smartvoip.pk'
WA = 'https://wa.me/923207246862'
NAV = [('products', 'Products'), ('features', 'Features'), ('help', 'Help'), ('contact', 'Contact')]
pages = []
# changes with the file, so that browsers never pair a new page with an old style sheet
CSS = hashlib.md5((ROOT / 'assets/site.css').read_bytes()).hexdigest()[:8]


def page(path, title, desc, body, robots=''):
    """path: '' for the home page, otherwise 'products/pbx'. {R} in the body is the way back to the root."""
    root = '/' if path == '404' else '../' * len([p for p in path.split('/') if p]) or './'
    top = path.split('/')[0]
    nav = ''.join(f'<a href="{{R}}{p}/"{" aria-current=page" if p == top else ""}>{n}</a>' for p, n in NAV)
    canon = '' if path == '404' else f'<link rel="canonical" href="{SITE}/{path + "/" if path else ""}">'
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:site_name" content="SITS SmartVoIP">
<meta name="theme-color" content="#1761a0">{robots}
{canon}
<link rel="icon" href="{{R}}favicon.ico">
<link rel="apple-touch-icon" href="{{R}}apple-touch-icon.png">
<link rel="stylesheet" href="{{R}}assets/site.css?v={CSS}">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header>
  <div class="wrap">
    <a class="brand" href="{{R}}" aria-label="SITS SmartVoIP home"><img src="{{R}}assets/logo.svg" alt="SmartVoIP" width="132" height="54"></a>
    <nav aria-label="Main">{nav}</nav>
    <a class="btn line" href="{WA}">WhatsApp us</a>
  </div>
</header>
<main id="main">
{body}
</main>
<footer>
  <div class="wrap">
    <ul>{''.join(f'<li><a href="{{R}}products/{s}/">SmartVoIP-{p["name"]}</a></li>' for s, p in PRODUCTS.items())}</ul>
    <p>SITS SmartVoIP is a brand of <a href="https://sits.com.pk">Smart IT Solutions</a>, Sialkot, Pakistan.</p>
    <p>SmartVoIP-PBX is based on MikoPBX and includes other open-source software under the GNU General Public License. Customers can request the source code from <a href="mailto:sales@sits.com.pk">sales@sits.com.pk</a>.</p>
  </div>
</footer>
</body>
</html>
'''
    out = out.replace('{R}', root).replace('aria-current=page', 'aria-current="page"')
    f = ROOT / ('404.html' if path == '404' else f'{path}/index.html' if path else 'index.html')
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out)
    if path != '404':
        pages.append(path)


def quote(text='Get a quote on WhatsApp'):
    return f'<div class="acts"><a class="btn main" href="{WA}">{text}</a><a class="btn line" href="tel:+923207246862">Call 0320-7246862</a></div>'


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


MODELS = '''<div class="tbl scroll" tabindex="0" role="region" aria-label="SmartVoIP-PBX models">
<table><thead><tr><th scope="col">Model</th><th scope="col">Extensions</th><th scope="col">Incoming lines</th><th scope="col">SIP trunks</th><th scope="col">Server hardware</th></tr></thead><tbody>
<tr><th scope="row">SmartPBX-50</th><td>50</td><td>4</td><td>4</td><td>Quad Core Xeon, 4 GB RAM, 128 GB SSD, 1 TB storage</td></tr>
<tr><th scope="row">SmartPBX-100</th><td>100</td><td>4</td><td>4</td><td>Quad Core Xeon, 8 GB RAM, 256 GB SSD, 2 TB storage</td></tr>
<tr><th scope="row">SmartPBX-250</th><td>250</td><td>8</td><td>8</td><td>Dual Quad Core Xeon, 32 GB RAM, 256 GB SSD, 8 TB RAID 1 storage</td></tr>
<tr><th scope="row">SmartPBX-500</th><td>500</td><td>12</td><td>12</td><td>Dual Quad Core Xeon, 64 GB RAM, 256 GB SSD, 16 TB RAID 1 storage</td></tr>
</tbody></table></div>'''

PRODUCTS = {
    'pbx': dict(name='PBX', tag='Telephone exchange in your own office',
        short='Runs on a server at your premises and connects your phone lines, desk phones and mobiles. Four sizes, up to 500 extensions.',
        lead='A complete telephone exchange on a server in your office. Your staff call each other free, share the outside lines and never miss who called.',
        fit=['Offices, factories, schools, clinics and shops with their own premises', 'Businesses replacing an old analogue exchange', 'Companies that want call records and recordings kept in their own building'],
        body=f'''<h2>How it works in your office</h2>
<p>Outside calls arrive on your landlines or on an internet phone line. The PBX plays your greeting, sends each caller to the right person and records the call if you want that. Calls between extensions stay on your own network, so they cost nothing and work without the internet.</p>
<h2>Models</h2>{MODELS}
<p>Lines and trunks can be planned around your needs. For more than 500 extensions, see <a href="{{R}}products/enterprise/">SmartVoIP-Enterprise</a>.</p>
<h2>Phones you can use</h2>{ul(['VoIP desk phones on your office network', 'A <a href="{R}products/mobile/">softphone on a mobile</a> or computer', 'The ordinary phones you already have, through an ATA adapter'])}
<h2>Managed in a web browser</h2><p>Your administrator adds staff, changes greetings and checks calls on a simple web page. Every page has a <a href="{{R}}help/">help guide</a>.</p>
<figure class="shot"><img src="{{R}}assets/screens/ivr-menu-modify.webp" alt="SmartVoIP-PBX web page for a voice menu, with fields for the greeting and the keys callers press" width="1280" height="800" loading="lazy"><figcaption>Setting up a voice menu in SmartVoIP-PBX</figcaption></figure>'''),
    'cc': dict(name='CC', tag='Call centre',
        short='Queues, an auto dialer and a CRM connection for your agents, with SIP trunks for international dialling. Made for new call centres that want to avoid a large investment.',
        lead='Everything your agents need to take and make calls, without the large investment of a traditional call centre system.',
        fit=['New call centres that want to start small', 'Sales, order and support teams that share incoming calls', 'Call centres that work with customers abroad'],
        body=f'''<h2>For incoming calls</h2>{ul(['Callers hear music and announcements while they wait for a free agent', 'You choose who rings next: everyone, in turn, or the agent who has waited longest', 'Agents get a short rest after each call before the next one', 'Long waits go to a supervisor or another number'])}
<h2>For outgoing calls</h2>{ul(['SIP trunks for international dialling', 'More than one trunk, with rules for which calls use which', 'An auto dialer that calls the people on your list and connects them to free agents', 'Tries busy and unanswered numbers again, only in the hours you choose', 'A do-not-call list that every campaign respects'])}
<h2>For your agents</h2>{ul(['A screen in the browser that shows who is calling', 'Your CRM opens at the right customer when the call arrives', 'A result, a note or a time to call back, saved with one click'])}
<figure class="shot"><img src="{{R}}assets/screens/agent-screen.webp" alt="Agent screen with the name and number of the customer, the campaign and buttons for the result of the call" width="1280" height="800" loading="lazy"><figcaption>The agent screen during a campaign call</figcaption></figure>
<p>The dialer and the CRM connection are explained in the guide <a href="{{R}}help/auto-dialer/">Call centre and auto dialer</a>.</p>
<h2>For supervisors</h2>{ul(['Listening to calls, for the supervisors you name', 'Recordings of the calls you choose to record', 'A searchable history of every call', 'Missed-call emails, so nobody is forgotten'])}
<p>We ran a call centre over VoIP ourselves in 2008, with SIP trunk lines from the US. We can advise you on lines, headsets, internet and seating as well as on the software.</p>
<div class="note"><p><strong>Licence:</strong> call centres and international calling are regulated in Pakistan. Check which registration your business needs with PTA and PSEB before you start.</p></div>'''),
    'cloud': dict(name='Cloud', tag='PBX hosted for you',
        short='The telephone exchange without a server in your office. We host and look after it, and your phones connect over the internet.',
        lead='The same telephone exchange, without a server to buy or look after. We host it, and your phones connect over the internet.',
        fit=['Small offices without a server room', 'Teams that work from home or from several places', 'New businesses that expect to grow or move'],
        body=f'''<h2>What we look after</h2>{ul(['The server and its updates', 'Setting up your extensions, greetings and routes', 'Support when something changes'])}
<h2>What you need</h2>{ul(['A reliable internet connection. Each call uses about 100 kbps in each direction', 'VoIP desk phones, or softphones on mobiles and computers', 'A backup, such as a mobile connection, if you can’t be without phones'])}
<h2>Cloud or your own server?</h2>
<div class="tbl"><table><thead><tr><th scope="col"></th><th scope="col">SmartVoIP-Cloud</th><th scope="col">SmartVoIP-PBX</th></tr></thead><tbody>
<tr><th scope="row">Server in your office</th><td>No</td><td>Yes</td></tr>
<tr><th scope="row">If the internet fails</th><td>Desk phones stop</td><td>Calls inside the office and on landlines continue</td></tr>
<tr><th scope="row">Recordings are kept</th><td>On our server</td><td>In your building</td></tr>
<tr><th scope="row">Landlines</th><td>Need a gateway in your office</td><td>Connect through a gateway in your office</td></tr>
<tr><th scope="row">Best for</th><td>Small or spread-out teams</td><td>One larger site</td></tr></tbody></table></div>'''),
    'mobile': dict(name='Mobile', tag='Office extension on your mobile',
        short='A softphone app that makes and receives calls on your office extension, wherever you are.',
        lead='Your office number in your pocket. Answer office calls on your mobile and call back without showing your private number.',
        fit=['Owners and managers who are often out', 'Sales and field staff', 'People who work from home'],
        body=f'''<h2>What you can do</h2>{ul(['Make and receive calls on your office extension', 'Call colleagues by extension number', 'Transfer a caller to someone in the office', 'Keep your private mobile number private'])}
<h2>What you need</h2>{ul(['An Android phone or iPhone', 'An extension on SmartVoIP-PBX, SmartVoIP-CC or SmartVoIP-Cloud', 'Wi-Fi or mobile data', 'For a PBX in your office: a VPN, which we set up, so that the PBX stays off the public internet'])}
<p>Call quality depends on your internet connection. If you prefer ordinary mobile calls, the PBX can also forward your office calls to your mobile number.</p>
<p>Phone settings are in the guide <a href="{{R}}help/phones/">Connect a phone</a>.</p>'''),
    'connect': dict(name='Connect', tag='Calls between your offices',
        short='Links head office, factory and branches, so staff dial each other by extension number.',
        lead='Join your head office, factory and branches into one phone system. Staff dial each other by extension, and calls between offices don’t use the phone company.',
        fit=['Companies with a city office and a factory', 'Shops, schools or clinics with several branches', 'Businesses with an office abroad'],
        body=f'''<h2>How it works</h2><p>Each office has its own SmartVoIP-PBX. We link them over your internet connections with an encrypted VPN and give each office its own range of numbers.</p>
<div class="tbl"><table><thead><tr><th scope="col">Example office</th><th scope="col">Extensions</th></tr></thead><tbody><tr><th scope="row">Sialkot head office</th><td>201 to 299</td></tr><tr><th scope="row">Factory</th><td>301 to 399</td></tr><tr><th scope="row">Lahore branch</th><td>401 to 499</td></tr></tbody></table></div>
<h2>What you gain</h2>{ul(['Short numbers between all offices', 'Callers can be transferred to another branch', 'If one office loses its internet, the others keep working', 'Small branches can use phones only, without their own PBX'])}
<h2>What you need</h2>{ul(['An internet connection in every office', 'A router that supports VPN. We can supply one'])}
<p>Your IT person can follow the guide <a href="{{R}}help/connect-offices/">Connect two offices</a>.</p>'''),
    'enterprise': dict(name='Enterprise', tag='Large corporate installations',
        short='For more than 500 extensions or many sites. We plan the system, hardware and phones around your organisation.',
        lead='For organisations with more than 500 extensions or many sites. We plan the system around the way you work.',
        fit=['Large factories and industrial groups', 'Hospitals, universities and housing schemes', 'Companies with many branches'],
        body=f'''<h2>How we work with you</h2><ol><li><strong>Survey.</strong> We visit your sites and list your lines, phones, network and numbers.</li><li><strong>Plan.</strong> You get a written design with hardware, numbering, security and backup.</li><li><strong>Pilot.</strong> One department uses the system first.</li><li><strong>Move.</strong> The other departments follow in stages, so the phones keep working.</li><li><strong>Support.</strong> We train your administrators and agree how support works.</li></ol>
<h2>What the plan covers</h2>{ul(['Servers sized for your number of calls, and what happens if one fails', 'Separate network for phones', 'Links between sites with <a href="{R}products/connect/">SmartVoIP-Connect</a>', 'Call centre departments with <a href="{R}products/cc/">SmartVoIP-CC</a>', 'Existing exchange and phones that you want to keep', 'Who may see call records and recordings'])}'''),
}


def directory(root='{R}'):
    return '<ul class="dir">' + ''.join(
        f'<li><h3><a href="{root}products/{s}/">SmartVoIP-<b>{p["name"]}</b></a></h3><div><strong>{p["tag"]}</strong><p>{p["short"]}</p></div></li>'
        for s, p in PRODUCTS.items()) + '</ul>'


FEATURES = [
    ('When someone calls', [
        ('Voice menus (IVR)', 'Callers press a key to reach the right department.', 'ivr-menu'),
        ('Call queues', 'Callers wait for the next free person, with music and announcements.', 'call-queues'),
        ('Incoming routes', 'Each phone line or number goes to its own person, menu or queue.', 'incoming-routes'),
        ('Office hours and holidays', 'At night and on holidays, callers hear a message or reach another number.', 'off-work-times'),
        ('Call blocking', 'Unwanted callers are refused, one number or a whole range.', 'call-control'),
        ('Routes for important callers', 'Your best customers go straight to the person you choose.', 'call-control'),
        ('Call forwarding', 'Calls move on when a phone is busy, not answered or switched off.', 'extensions'),
        ('Voicemail to email', 'Messages arrive in your inbox.', 'mail-settings')]),
    ('During a call', [
        ('Call transfer', 'Pass a caller to a colleague, with or without speaking first.', 'calling'),
        ('Call parking', 'Park the call here and collect it from another phone.', 'calling'),
        ('Call pickup', 'Answer a colleague’s ringing phone from your own.', 'calling'),
        ('Paging', 'Dial a code and speak through the loudspeakers of your desk phones.', 'call-control'),
        ('Conferences', 'Several people talk in one room, protected by a PIN.', 'conference-rooms'),
        ('Music on hold', 'Callers hear your own music or message.', 'sound-files'),
        ('Encrypted calls', 'Phones that support TLS can use an encrypted connection.', 'phones')]),
    ('For the manager', [
        ('Call recording', 'Record everyone, or only the people you choose.', 'extensions'),
        ('Call history', 'Search every call and play its recording.', 'call-detail-records'),
        ('Live dashboard', 'See every call, phone and line. Join a call, take it over or end it.', 'smart-dashboard'),
        ('Listening to calls', 'Supervisors you name can listen, and every use is logged.', 'call-control'),
        ('Missed-call emails', 'Know who called, and call them back.', 'mail-settings'),
        ('Choice of phone lines', 'Send each type of call through the line you prefer.', 'outbound-routes'),
        ('Links between offices', 'Dial other branches by extension number.', 'connect-offices'),
        ('AI assistant', 'Ask questions such as “Who called and didn’t get through?”', 'ai-assistant')]),
    ('For a call centre (SmartVoIP-CC)', [
        ('Auto dialer', 'Calls the people on your list and connects them to free agents.', 'auto-dialer'),
        ('Agent screen', 'Shows who is on the line, and records the result of the call.', 'auto-dialer'),
        ('CRM connection', 'Opens the customer in your CRM when the call arrives.', 'auto-dialer')]),
    ('For your IT person', [
        ('Web management', 'Everything is set in a browser, in 26 languages.', 'getting-started'),
        ('Firewall', 'Only the networks you choose can reach the PBX.', 'firewall'),
        ('Intrusion protection', 'Blocks addresses that guess passwords.', 'fail2-ban'),
        ('Staff import', 'Add many extensions at once from a CSV file.', 'extensions'),
        ('Backup and restore', 'Everything is saved every night and can return on a new server.', 'backup'),
        ('Storage control', 'Choose how long recordings are kept, and move old ones to S3 storage.', 'storage'),
        ('API access', 'Connect a CRM or other program with limited rights.', 'api-keys')]),
]


def load_help():
    out = []
    for block in re.split(r'^@@ ', (ROOT / 'tools/help.md').read_text(), flags=re.M)[1:]:
        head, text = block.split('\n', 1)
        slug, group, title, desc = [x.strip() for x in head.split(' | ')]
        out.append(dict(slug=slug, group=group, title=title, desc=desc, text=text))
    return out


def render(text):
    text = re.sub(r'^!\[([\w-]+)\]\((.*)\)$', lambda m: f'<figure class="shot"><img src="{{R}}assets/screens/{m[1]}.webp" alt="{html.escape(m[2])}" width="1280" height="800" loading="lazy"><figcaption>{m[2]}</figcaption></figure>', text, flags=re.M)
    h = markdown.markdown(text, extensions=['tables', 'sane_lists'])
    h = h.replace('<blockquote>', '<div class="note">').replace('</blockquote>', '</div>')
    h = h.replace('<table>', '<div class="tbl"><table>').replace('</table>', '</table></div>')
    h = re.sub(r'<th>(.*?)</th>', r'<th scope="col">\1</th>', h)

    def link(m):
        kind, target = m[1], m[2]
        if kind == 'help' and target not in SLUGS:
            sys.exit(f'unknown help page: {target}')
        return f'href="{{R}}{"help/" if kind == "help" else ""}{target}/"'
    return re.sub(r'href="(help|page):([\w/-]+)"', link, h)


HELP = load_help()
SLUGS = {h['slug'] for h in HELP}
GROUPS = list(dict.fromkeys(h['group'] for h in HELP))

# ---------------------------------------------------------------- home
home_old = (ROOT / 'tools/home.html').read_text()
page('', 'SITS SmartVoIP: business telephone systems in Pakistan',
     'Office telephone exchanges, call centres, cloud PBX and interoffice calling from Smart IT Solutions, Sialkot.',
     home_old.replace('{DIRECTORY}', directory()))

# ---------------------------------------------------------------- products
page('products', 'Products | SITS SmartVoIP', 'Six SmartVoIP products: office PBX, call centre, cloud PBX, mobile softphone, interoffice links and enterprise systems.',
     f'''<section class="page"><div class="wrap"><h1>Products</h1><p class="lead">Six products that work together. Start with one and add others as you grow.</p>{directory()}
<h2 class="band">Which one do you need?</h2>
<div class="tbl"><table><thead><tr><th scope="col">Your situation</th><th scope="col">Start with</th></tr></thead><tbody>
<tr><td>One office, factory or school with up to 500 phones</td><td><a href="{{R}}products/pbx/">SmartVoIP-PBX</a></td></tr>
<tr><td>A small team without a server room</td><td><a href="{{R}}products/cloud/">SmartVoIP-Cloud</a></td></tr>
<tr><td>Agents who take or make calls all day</td><td><a href="{{R}}products/cc/">SmartVoIP-CC</a></td></tr>
<tr><td>Staff who are often out of the office</td><td><a href="{{R}}products/pbx/">SmartVoIP-PBX</a> or <a href="{{R}}products/cloud/">Cloud</a>, with <a href="{{R}}products/mobile/">SmartVoIP-Mobile</a></td></tr>
<tr><td>Several offices that call each other</td><td><a href="{{R}}products/connect/">SmartVoIP-Connect</a></td></tr>
<tr><td>More than 500 phones, or many sites</td><td><a href="{{R}}products/enterprise/">SmartVoIP-Enterprise</a></td></tr>
</tbody></table></div>{quote()}</div></section>''')
for s, p in PRODUCTS.items():
    others = ''.join(f'<li><a href="{{R}}products/{o}/">SmartVoIP-{q["name"]}</a></li>' for o, q in PRODUCTS.items() if o != s)
    page(f'products/{s}', f'SmartVoIP-{p["name"]}: {p["tag"].lower() if s != "cloud" else p["tag"]}', p['short'],
         f'''<section class="page"><div class="wrap"><h1>SmartVoIP-{p["name"]}</h1><p class="lead">{p["lead"]}</p>{quote()}
<div class="cols band"><div class="prose">{p["body"]}</div>
<aside class="side"><h2>A good choice for</h2>{ul(p["fit"])}<a class="btn main" href="{WA}">Ask for a quote</a><h2 style="margin-top:2rem">Other products</h2><ul>{others}</ul></aside></div></div></section>''')

# ---------------------------------------------------------------- features
blocks = ''.join(f'<h2 class="band">{g}</h2><dl class="fgrid">' + ''.join(f'<div><dt>{n}</dt><dd>{d} <a href="{{R}}help/{h}/" aria-label="Guide: {n}">Guide</a></dd></div>' for n, d, h in fs) + '</dl>' for g, fs in FEATURES)
for _, fs in FEATURES:
    for _, _, h in fs:
        assert h in SLUGS, h
page('features', 'Features | SITS SmartVoIP', 'Voice menus, queues, call recording, transfer, conferences, office hours, security and more.',
     f'<section class="page"><div class="wrap"><h1>Features</h1><p class="lead">What SmartVoIP-PBX does for callers, staff, managers and your IT person. Each feature links to its guide.</p>{blocks}{quote()}</div></section>')

# ---------------------------------------------------------------- help
topics = ''.join(f'<section><h2>{g}</h2><ul>' + ''.join(f'<li><a href="{{R}}help/{h["slug"]}/">{h["title"]}</a><span>{h["desc"]}</span></li>' for h in HELP if h['group'] == g) + '</ul></section>' for g in GROUPS)
page('help', 'Help | SITS SmartVoIP', 'Guides for every page of SmartVoIP-PBX, from first setup to solving problems.',
     f'<section class="page"><div class="wrap"><h1>Help</h1><p class="lead">Guides for SmartVoIP-PBX, in the same order as its menu. New here? Begin with <a href="{{R}}help/getting-started/">First setup</a>.</p><div class="topics">{topics}</div><p class="intro band">Can’t find the answer? Call support on <a href="tel:+923271909400">0327-1909400</a>.</p></div></section>')
for h in HELP:
    toc = ''.join(f'<h2>{g}</h2><ul>' + ''.join(f'<li><a href="{{R}}help/{o["slug"]}/"{" aria-current=page" if o is h else ""}>{o["title"]}</a></li>' for o in HELP if o['group'] == g) + '</ul>' for g in GROUPS)
    page(f'help/{h["slug"]}', f'{h["title"]} | SmartVoIP-PBX help', h['desc'],
         f'''<section class="page"><div class="wrap help"><details class="toc"><summary>All help topics</summary>{toc}</details>
<article><h1>{h["title"]}</h1><p class="lead">{h["desc"]}</p><div class="prose" style="margin-top:2rem">{render(h["text"])}</div>
<p class="intro band">Still stuck? Call support on <a href="tel:+923271909400">0327-1909400</a> or <a href="{{R}}contact/">contact us</a>.</p></article></div></section>
<script>if(matchMedia('(min-width:861px)').matches)document.querySelector('.toc').open=true</script>''')

# ---------------------------------------------------------------- contact, 404
CONTACT = '''<dl><dt>Sales</dt><dd><a href="tel:+923207246862">0320-7246862</a> (phone and WhatsApp)<br><a href="mailto:sales@sits.com.pk">sales@sits.com.pk</a></dd>
<dt>Support</dt><dd><a href="tel:+923271909400">0327-1909400</a></dd>
<dt>Office</dt><dd><a href="tel:+92524595511">(052) 4595511</a>, <a href="tel:+92524595603">4595603</a></dd>
<dt>Visit</dt><dd><address>Smart IT Solutions<br>Office #1, Uberoi Bldg.,<br>Paris Road, Sialkot</address></dd></dl>'''
page('contact', 'Contact | SITS SmartVoIP', 'Call, WhatsApp or visit Smart IT Solutions in Sialkot.',
     f'''<section class="contact" style="background:none"><div class="wrap"><div><h1 style="font-size:clamp(2rem,4.4vw,3.1rem);font-weight:600">Contact us</h1><p class="lead">For a quote, tell us:</p><div class="prose">{ul(['how many people need a phone', 'how many outside lines you have', 'how many offices you want to connect', 'whether you want to keep your present phones'])}</div>{quote('Message us on WhatsApp')}</div>{CONTACT}</div></section>''')
page('404', 'Page not found | SITS SmartVoIP', 'This page does not exist.',
     '<section class="page"><div class="wrap"><h1>This page doesn’t exist</h1><p class="lead">The address may be wrong, or the page may have moved.</p><div class="acts"><a class="btn main" href="{R}help/">Go to help</a><a class="btn line" href="{R}">Go to the home page</a></div></div></section>',
     '\n<meta name="robots" content="noindex">')

(ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{SITE}/{p + "/" if p else ""}</loc></url>\n' for p in pages) + '</urlset>\n')
(ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nDisallow: /tools/\nSitemap: {SITE}/sitemap.xml\n')
print(len(pages), 'pages')
