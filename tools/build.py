#!/usr/bin/env python3
"""Writes index.html. Edit this file, then run: python3 tools/build.py"""
from pathlib import Path

# name: (icon file, brand colour)
ICONS = {
 "Red Hat":("redhat","#ee0000"),"Commerzbank":("commerzbank","#b8900a"),"Bosch":("bosch","#ea0016"),
 "Linux":("linux","#b58900"),"Rocky Linux":("rockylinux","#10b981"),"Debian":("debian","#a81d33"),
 "Ansible":("ansible","#ee0000"),"Python":("python","#3776ab"),"Bash":("gnubash","#3e8e1e"),
 "Docker":("docker","#2496ed"),"OpenShift":("redhatopenshift","#ee0000"),"Kubernetes":("kubernetes","#326ce5"),
 "GitLab":("gitlab","#e2570b"),"Jenkins":("jenkins","#d24939"),"Gitea":("gitea","#4f8a20"),
 "GitHub Actions":("githubactions","#2088ff"),"Git":("git","#f03c2e"),"GitHub":("github","#586069"),
 "PostgreSQL":("postgresql","#4169e1"),"Airflow":("apacheairflow","#017cee"),"Redis":("redis","#d82c20"),
 "Nginx":("nginx","#009639"),"TLS/PKI":("letsencrypt","#1f5f99"),"Vault":("vault","#8a6d00"),
 "GCP":("googlecloud","#4285f4"),"RHEL":("redhat","#ee0000"),"Nutanix":("nutanix","#024da1"),
 "C":("c","#5c6bc0"),"Azure":("microsoftazure","#0078d4"),"AWS":("amazonaws","#c77700"),"LinkedIn":("linkedin","#0a66c2"),"PSP":("playstation","#0070d1"),"MCP":("modelcontextprotocol","#777777"),
 "TypeScript":("typescript","#3178c6"),"React":("react","#087ea4"),"pnpm":("pnpm","#c77700"),"Express":("express","#777777"),
 "Ansible Automation Platform":("ansible","#ee0000"),"Ansible Vault":("ansible","#ee0000"),"Docker Compose":("docker","#2496ed"),
 "Podman":("podman","#892ca0"),"ESP32":("espressif","#e7352c"),"ESP8266":("espressif","#e7352c"),
}

APPS = {"Zabbix":"zabbix","NetBox":"netbox","Snipe-IT":"snipe-it","PRTG":"prtg","Sophos":"sophos","Oracle":"oracle","Nutanix":"nutanix",
 "Frigate":"frigate","Home Assistant":"home-assistant","n8n":"n8n","NocoDB":"nocodb","Uptime Kuma":"uptime-kuma","Metabase":"metabase",
 "Tailscale":"tailscale","Glance":"glance","Dufs":"dufs","Unbound":"unbound","Celery":"celery","Speedtest Tracker":"speedtest-tracker","WUD":"whats-up-docker"}
ASSETS = Path(__file__).resolve().parent.parent / "assets"

def icon(name):
    if name in APPS:
        f = next(ASSETS.glob(f"apps/{APPS[name]}.*"))
        return f'<img class="app" src="assets/apps/{f.name}" width="18" height="18" alt="">'
    if name not in ICONS:
        return ""
    f, c = ICONS[name]
    return f'<i class="ic" aria-hidden="true" style="--i:url(icons/{f}.svg);--c:{c}"></i>'

def chips(*names):
    return '<ul class="chips">' + "".join(f"<li>{icon(n)}{n}</li>" for n in names) + "</ul>"

# (company chips, title, one line, tech, details, links)
JOB = [(('Red Hat', 'Commerzbank'), 'RHEL 7 to 8 at bank scale', 'Automated migration under BaFin and GDPR rules.', ('Ansible', 'GCP', 'Azure', 'VMware'), [('Problem', 'A bank’s servers had to move to a new major release.'), ('Built', 'Ansible automation for the migration, and automated provisioning on GCP, Azure and VMware.'), ('Result', '3,000 servers migrated from RHEL 7 to 8.')], ''),
 ((), 'CI/CD for every application', 'Critical infrastructure. Apps built and deployed from Git and variables.', ('Airflow', 'Zabbix', 'NetBox', 'Gitea', 'Snipe-IT', 'Git', 'Ansible Automation Platform', 'Jenkins', 'Docker Compose', 'Ansible Vault'), [('Built', 'Pipelines for Airflow, Zabbix, NetBox, Gitea, Snipe-IT and the other applications: images and configuration are built from the repository and per-environment variables, then deployed by Ansible.'), ('Flow', 'A merge to stage or main triggers the deployment through a webhook. Separate variables and vaults for each project and environment.'), ('Secrets', 'Git deploy keys injected through a custom credential type. Private Python packages pulled with BuildKit secrets.')], ''),
 ((), 'Automated backup and restore for PowerOn', 'The distribution management system (ADMS) of an electricity network.', ('Ansible', 'Oracle', 'Linux'), [('Built', 'Backup of PowerOn automated with Ansible, with verification of the backups.'), ('Restore', 'Restore automated with Ansible as well.')], ''),
 ((), 'Several Airflow projects per host', 'Critical infrastructure.', ('Ansible', 'Airflow', 'Docker'), [('Problem', 'The deployment allowed one project per environment. A second one would have overwritten the first one’s containers and database volume.'), ('Built', 'Separate names, ports, volumes and variables per project, with a port conflict check before every deployment.'), ('Decision', 'Keep all existing names, so the running project did not have to move.'), ('Result', 'Merged. Rendered templates for the existing project stayed byte-identical.')], ''),
 ((), 'Safe access to an isolated zone', 'Deny by default, verified TLS.', ('Nginx', 'Squid', 'TLS/PKI'), [('Problem', 'A monitoring system in an isolated zone needed HTTPS access from the corporate network and limited access outbound.'), ('Built', 'An Nginx reverse proxy with verified TLS backends and a Squid outbound proxy.'), ('Decision', 'Deny by default. Squid only reaches hosts and domains on an allowlist.'), ('Result', 'HTTPS access confirmed working and the deny rule tested.')], ''),
 (('Red Hat', 'Bosch'), 'OpenShift infrastructure as code', 'Banking IT and industry.', ('Ansible', 'OpenShift'), [('Fiducia &amp; GAD', 'Infrastructure as code with Ansible for a large OpenShift environment, under BaFin and GDPR requirements.'), ('Bosch', 'Infrastructure as code with Ansible and OpenShift for hybrid cloud.')], '')]

OWN = [((), 'Cross-architecture porting: ARM to MIPS', 'Handheld C code bases recompiled natively for the PSP. No emulation.', ('C', 'PSP', 'Docker', 'GitHub Actions'), [('Target', 'Source hardware is ARM7TDMI with a tile-based PPU. Target is the MIPS Allegrex with its own Graphics Engine, memory map and fault behaviour.'), ('Platform layer', 'PPU rendering remapped to the Graphics Engine (4-bit palettised textures, alpha channel as stencil), with a software renderer as reference. Audio, input, timing and save handling. Kernel-mode PRX plugins.'), ('Memory map', 'Source cartridge addresses collide with the PSP user load address, so the binary is relinked above them.'), ('Verification', 'PPSSPP patched to trap unaligned access and FPU exceptions like real hardware, plus scripted regression runs and GPU-to-software frame comparison.'), ('Result', '60 fps full screen on a PSP-3000 (sharp and raw filters). CI builds and tagged releases. Built with AI coding agents.')], '<a href="https://github.com/Linkyrex/minish-cap-psp">Port A</a><a href="https://github.com/Linkyrex/pmd-red-psp">Port B</a><a href="https://github.com/Linkyrex/firered-psp-extras">Patch set</a><a href="https://github.com/Linkyrex/mh3-icon-swap">Kernel plugin</a>'),
 ((), 'Long-term memory for AI agents', 'Own project. One database for every session.', ('PostgreSQL', 'MCP', 'Docker'), [('Problem', 'AI assistants forget between sessions, and notes kept on one machine do not follow you.'), ('Built', 'A PostgreSQL database that assistants read and write through the Model Context Protocol, with hourly backups.'), ('Decision', 'One database as the source of truth, instead of note files on each machine.'), ('Result', 'I use it daily as my worklog across sessions.')], '<a href="https://github.com/Linkyrex/mindmap">Code on GitHub</a>'),
 ((), 'API Explorer', '32 public APIs, live requests from the browser.', ('TypeScript', 'React', 'pnpm', 'GitHub Actions'), [('Built', 'A TypeScript monorepo with a React front end that calls public APIs without keys and shows the JSON response.'), ('Delivery', 'Built and deployed to GitHub Pages by a GitHub Actions workflow.')], '<a href="https://linkyrex.github.io/Api-Showcase-Hub/">Live demo</a><a href="https://github.com/Linkyrex/Api-Showcase-Hub">Code</a>'),
 ((), 'Thai gold price dashboard', 'Live baht-gold price from international market data.', ('TypeScript', 'React', 'Express', 'PostgreSQL'), [('Built', 'An Express API and a React chart dashboard with price history over selectable ranges.'), ('Conversion', 'Converts the XAU spot price and the USD/THB rate into the price of 1 baht of Thai ornament gold (15.244 g, 96.5% purity).'), ('Caching', 'External APIs are cached in memory, so refreshes do not hammer them.')], '<a href="https://github.com/Linkyrex/bhat-check">Code</a>')]

def card(who, title, line, tech, details, links):
    who_html = chips(*who) if who else ""
    d = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in details)
    links_html = f'<p class="links">{links}</p>' if links else ""
    return (f'<article>{who_html}<h3>{title}</h3><p>{line}</p><dl>{d}</dl>{chips(*tech)}{links_html}</article>')

# (years, logo, company, role, one line)
JOBS = [
 ("2024 – 2026", "Linux", "Computer &amp; Network Solutions, New Zealand", "Senior Software Integrator and Automation Expert", ["Set up CI/CD for every application: built and deployed from Git and variables with Ansible","Automated and verified PowerOn backup and restore with Ansible","Ran RHEL, Rocky and Debian systems for an electricity distributor, including a segmented SCADA environment","Built Ansible deployments for containerized Airflow and PostgreSQL, started from Git","Found a production database missing from nightly backups and a script that reported success after failed dumps","Set up Gitea, Zabbix, NetBox and Snipe-IT with backup, documentation and runbooks"]),
 ("2024", "Jenkins", "THIS IS! Digital Media Group, Bangkok", "DevOps Engineer", ["Maintained Jenkins pipelines and container deployments with Docker and Kubernetes on Azure"]),
 ("2019 – 2023", "Red Hat", "Red Hat, Munich", "IT Consultant", ["Commerzbank: migrated 3,000 servers from RHEL 7 to 8 with Ansible; automated provisioning on GCP, Azure and VMware","Fiducia &amp; GAD: infrastructure as code with Ansible for a large OpenShift environment","Bosch: infrastructure as code with Ansible and OpenShift for hybrid cloud"]),
 ("2016 – 2017", None, "emenes GmbH", "Postproduction Trainee", ["Internship"]),
 ("2014 – 2016", None, "DIG GmbH", "Technical Support, ISP", []),
]
# exact months as on the CV
MONTHS = ["02/2024 – 12/2026","01/2024 – 02/2024","09/2019 – 11/2023","09/2016 – 02/2017","2014 – 2016"]

def job(i, j):
    _, logo, company, role, line = j
    extra = chips("Commerzbank", "Fiducia &amp; GAD", "Bosch") if logo == "Red Hat" else ""
    file = {0: "cns.svg", 1: "dmg.png", 3: "emenes.svg", 4: "dig.png"}.get(i)
    if file:
        tag = f'<p><span class="logo {file.split(".")[0]}"><img src="assets/logos/{file}" alt=""></span></p>'
    else:
        tag = chips("Red Hat") if logo == "Red Hat" else ""
    return (f'<li><div>{tag}<p class="when">{MONTHS[i]}</p><h3>{company}</h3>'
            f'<p><b>{role}</b></p>' + ('<ul class="points">' + ''.join(f'<li>{x}</li>' for x in line) + '</ul>' if line else '') + extra + "</div></li>")

SKILLS = [
 ("Linux", ("RHEL","Rocky Linux","Debian")),
 ("Automation", ("Ansible","Ansible Automation Platform","Ansible Vault","Python","Bash")),
 ("Containers", ("Docker","Docker Compose","Podman","OpenShift","Kubernetes")),
 ("CI/CD and Git", ("GitLab","Jenkins","Gitea","GitHub Actions")),
 ("Data", ("PostgreSQL","Airflow","Redis","Oracle")),
 ("Security and network", ("Nginx","Squid","TLS/PKI","LDAP / AD","Entra ID","Vault")),
 ("Cloud and virtual", ("GCP","Azure","AWS","VMware","Nutanix","Hyper-V")),
 ("Monitoring", ("Zabbix","PRTG")),
 ("Applications at work", ("Airflow","Zabbix","NetBox","Gitea","Snipe-IT","Jenkins","Ansible Automation Platform","Vault","Nginx","Squid","PostgreSQL","Redis","Celery","PowerOn","Oracle","NinjaOne","Sophos","PRTG")),
 ("Integrations", ("Accelo","Xero","IT Quoter")),
 ("Homelab", ("Home Assistant","Frigate","n8n","NocoDB","Metabase","Uptime Kuma","Glance","Dufs","Unbound","Tailscale","Speedtest Tracker","WUD")),
 ("Embedded (own projects)", ("C","ESP32","ESP8266")),
]

TITLE = "Tobias Allmendinger – Linux, DevOps and Automation Engineer"
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="Remote Linux, DevOps and automation engineer. Ansible, containers, CI/CD. IBM / Red Hat alumni, based in Thailand (UTC+7).">
<link rel="canonical" href="https://linkyrex.github.io/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://linkyrex.github.io/">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="I automate and run Linux infrastructure. IBM / Red Hat alumni, working remote from Thailand (UTC+7).">
<meta property="og:image" content="https://linkyrex.github.io/assets/social.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/style.css">
<script>try{{var t=localStorage.getItem('theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar wrap">
  <nav aria-label="Sections"><a href="#work">Work</a><a href="#open-source">Open source</a><a href="#experience">Experience</a><a href="#skills">Skills</a><a href="#contact">Contact</a></nav>
  <button id="theme" type="button" aria-label="Switch colour theme" style="visibility:hidden">◐</button>
</header>
<main id="main" class="wrap">
<section class="hero">
  <img src="assets/photo.jpg" width="420" height="560" fetchpriority="high" alt="Portrait of Tobias Allmendinger">
  <div>
    <h1>Tobias Allmendinger</h1>
    <p class="role">Senior Linux, DevOps and Automation Engineer</p>
    <p>I automate and run Linux infrastructure with Ansible, containers and CI/CD, mostly in banking and critical infrastructure.</p>
    {chips("Red Hat","Ansible","Docker","Kubernetes")}
    <p class="meta">IBM / Red Hat alumni · Remote, Thailand (UTC+7) · German, English</p>
    <ul class="actions">
      <li><a class="primary" href="assets/CV_Tobias_Allmendinger.pdf" download>Download CV</a></li>
      <li><a href="mailto:tobiall@hotmail.de">Email me</a></li>
      <li><a href="https://github.com/Linkyrex">{icon("GitHub")}GitHub</a></li>
      <li><a href="https://www.linkedin.com/in/tobiasallmendinger">{icon("LinkedIn")}LinkedIn</a></li>
    </ul>
  </div>
</section>

<section id="work" aria-labelledby="work-h">
  <h2 id="work-h">Professional work</h2>
  <div class="grid">{"".join(card(*w) for w in JOB)}</div>
</section>

<hr>

<section id="open-source" aria-labelledby="os-h">
  <h2 id="os-h">Open source and own projects</h2>
  <div class="grid">{"".join(card(*w) for w in OWN)}</div>
  <p class="more">Upstream: <a href="https://github.com/Xowie89/The-farmer-was-replaced/pull/1">merged pull request</a> · <a href="https://github.com/go-gitea/gitea/issues/31304">bug report to Gitea</a></p>
  <p class="fine">Porting repositories contain no ROMs or game assets.</p>
</section>

<section aria-labelledby="ai-h">
  <h2 id="ai-h">How I work with AI coding agents</h2>
  <p>I use them every day. They draft code and search faster than I can. I stay responsible for the result: I review the changes, test them, and check behaviour on the real system before I call it done.</p>
</section>

<section id="experience" aria-labelledby="exp-h">
  <h2 id="exp-h">Experience</h2>
  <ol class="timeline">{"".join(job(i, j) for i, j in enumerate(JOBS))}</ol>
  <p><b>B.Sc. Computer Science in Media</b>, Hochschule Furtwangen, 2015 – 2019<br>HackerRank 2023: Go and REST API (Intermediate)</p>
</section>

<section id="skills" aria-labelledby="skills-h">
  <h2 id="skills-h">Skills</h2>
  <dl class="skills">{"".join(f"<dt>{k}</dt><dd>{chips(*v)}</dd>" for k, v in SKILLS)}</dl>
</section>

<section id="contact" aria-labelledby="contact-h">
  <h2 id="contact-h">Contact</h2>
  <p>Open to remote Linux, DevOps, automation, platform and support roles.</p>
  <ul class="actions"><li><a class="primary" href="mailto:tobiall@hotmail.de">tobiall@hotmail.de</a></li></ul>
</section>
</main>
<footer class="wrap"><p>© 2026 Tobias Allmendinger · Logos belong to their owners.</p></footer>
<script src="assets/theme.js" defer></script>
</body>
</html>
'''
Path(__file__).resolve().parent.parent.joinpath("index.html").write_text(page)
