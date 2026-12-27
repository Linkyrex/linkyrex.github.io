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
 "C":("c","#5c6bc0"),"PSP":("playstation","#0070d1"),"MCP":("modelcontextprotocol","#777777"),
}

def icon(name):
    if name not in ICONS:
        return ""
    f, c = ICONS[name]
    return f'<i class="ic" aria-hidden="true" style="--i:url(icons/{f}.svg);--c:{c}"></i>'

def chips(*names):
    return '<ul class="chips">' + "".join(f"<li>{icon(n)}{n}</li>" for n in names) + "</ul>"

def art(body):
    return f'<svg class="art" viewBox="0 0 320 96" aria-hidden="true">{body}</svg>'

def box(x, y, w, h, cls=""):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'

def text(x, y, s, cls=""):
    return f'<text class="{cls}" x="{x}" y="{y}" text-anchor="middle">{s}</text>'

ARROW = lambda x: f'<path d="M{x} 48h34m-9-8 9 8-9 8"/>'

SERVERS = "".join(box(x, y, 64, 20) + f'<circle cx="{x+11}" cy="{y+10}" r="3"/>' for x in (16,) for y in (12, 38, 64))
ART_MIGRATE = art(SERVERS + ARROW(100) + text(194, 58, "3,000", "big") + text(194, 78, "servers") + box(250, 30, 56, 36, "on") + text(278, 54, "8", "inv"))
ART_PROJECTS = art("".join(box(x, 14, 82, 56) + box(x+10, 24, 62, 12, "on") + box(x+10, 44, 62, 12, "on") + text(x+41, 88, l)
                           for x, l in ((16, "project A"), (119, "project B"), (222, "project C"))))
ART_PROXY = art(box(8, 26, 72, 44) + text(48, 53, "office") + ARROW(88)
                + '<path class="on" d="M160 12l34 12v24c0 20-14 32-34 38-20-6-34-18-34-38V24z"/><path class="tick" d="M146 48l10 10 18-20"/>'
                + ARROW(198) + box(240, 26, 72, 44) + text(276, 53, "isolated"))
ART_DISK = art(text(62, 52, "93%", "big dim") + text(62, 74, "before") + ARROW(143) + text(258, 52, "78%", "big") + text(258, 74, "after"))
ART_PSP = art(box(72, 10, 176, 76, "") + box(114, 20, 92, 52, "on") + '<path d="M93 38v18m-9-9h18"/><circle cx="227" cy="38" r="5"/><circle cx="227" cy="58" r="5"/>'
              + text(160, 52, "60 fps", "inv"))
DB = '<path class="on" d="M134 26c0-16 52-16 52 0v44c0 16-52 16-52 0z"/><path class="tick" d="M134 26c0 14 52 14 52 0M134 48c0 14 52 14 52 0"/>'
ART_MEMORY = art(box(14, 30, 70, 36) + text(49, 53, "agent") + '<path d="M90 48h38m-9-8 9 8-9 8M100 40l-9 8 9 8"/>' + DB
                 + '<path d="M192 48h38m-9-8 9 8-9 8M202 40l-9 8 9 8"/>' + box(236, 30, 70, 36) + text(271, 53, "agent"))

# (art, company chips, title, one line, tech, details, links)
WORK = [
 (ART_MIGRATE, ("Red Hat","Commerzbank"), "RHEL 7 to 8 at bank scale", "Automated migration under BaFin and GDPR rules.",
  ("Ansible","GCP","Azure","VMware"),
  [("Problem","A bank’s servers had to move to a new major release."),("Built","Migration automation and automated provisioning."),("Result","3,000 servers migrated.")], ""),
 (ART_PROJECTS, (), "Several Airflow projects per host", "Critical infrastructure. No collisions, no moves.",
  ("Ansible","Airflow","Docker"),
  [("Problem","A second project would have overwritten the first one’s containers and database."),("Built","Separate names, ports and volumes, plus a port check before deployment."),("Decision","Keep existing names."),("Result","Merged. Existing templates stayed byte-identical.")], ""),
 (ART_PROXY, (), "Safe access to an isolated zone", "Deny by default, verified TLS.",
  ("Nginx","Squid","TLS/PKI"),
  [("Problem","A monitoring system needed HTTPS in and limited access out."),("Built","Reverse proxy and outbound proxy."),("Decision","Allow only listed hosts and domains."),("Result","HTTPS confirmed, deny rule tested.")], ""),
 (ART_DISK, (), "Full disk fixed while running", "Production cleanup without stopping services.",
  ("PostgreSQL","Airflow","Linux"),
  [("Problem","Disk almost full, 30 days of logs had to stay."),("Built","Compressed old logs, deleted old rows in weekly chunks."),("Decision","No truncate: chunks were lower risk.")], ""),
 (ART_PSP, (), "GBA games running natively on PSP", "Own project. Low-level C, tested on real hardware.",
  ("C","PSP","Docker"),
  [("Problem","Run decompiled games without an emulator."),("Built","Ports on top of community projects, with AI coding agents."),("Decision","Make the test emulator as strict as the hardware."),("Result","Minish Cap: 60 fps full screen on a PSP-3000 (sharp and raw filters)."),("Note","No ROMs included. Not affiliated with Nintendo or other rights holders.")],
  '<a href="https://github.com/Linkyrex/minish-cap-psp">Minish Cap</a> <a href="https://github.com/Linkyrex/pmd-red-psp">Mystery Dungeon</a>'),
 (ART_MEMORY, (), "Long-term memory for AI agents", "Own project. One database for every session.",
  ("PostgreSQL","MCP","Docker"),
  [("Problem","Assistants forget, and local notes do not follow you."),("Built","A database they read and write over MCP, with hourly backups."),("Decision","One source of truth, not files per machine."),("Result","My daily worklog.")],
  '<a href="https://github.com/Linkyrex/mindmap">Source</a>'),
]

def card(a, who, title, line, tech, details, links):
    who_html = chips(*who) if who else ""
    d = "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in details)
    links_html = f'<p class="links">{links}</p>' if links else ""
    return (f'<article>{a}{who_html}<h3>{title}</h3><p>{line}</p>{chips(*tech)}'
            f'<details><summary>How</summary><dl>{d}</dl></details>{links_html}</article>')

# (years, logo, company, role, one line)
JOBS = [
 ("2024 – 2026", "Linux", "Computer &amp; Network Solutions, New Zealand", "Senior Software Integrator and Automation Expert", "Linux, Ansible and containers for an electricity distributor"),
 ("2024", "Jenkins", "THIS IS! Digital Media Group, Bangkok", "DevOps Engineer", "Jenkins, Docker and Kubernetes on Azure"),
 ("2019 – 2023", "Red Hat", "Red Hat, Munich", "IT Consultant", "Ansible and OpenShift for banking and industry"),
 ("2016 – 2017", None, "emenes GmbH", "Postproduction Trainee", "Internship"),
 ("2014 – 2016", None, "DIG GmbH", "Technical Support, ISP", ""),
]
# exact months as on the CV
MONTHS = ["02/2024 – 12/2026","01/2024 – 02/2024","09/2019 – 11/2023","09/2016 – 02/2017","2014 – 2016"]

def job(i, j):
    _, logo, company, role, line = j
    extra = chips("Commerzbank", "Fiducia &amp; GAD", "Bosch") if logo == "Red Hat" else ""
    mark = icon(logo) if logo else f"<small>{company.split()[0]}</small>"
    return (f'<li><span class="mark">{mark}</span><div><p class="when">{MONTHS[i]}</p><h3>{company}</h3>'
            f'<p><b>{role}</b></p>' + (f'<p class="org">{line}</p>' if line else "") + extra + "</div></li>")

SKILLS = [
 ("Linux", ("RHEL","Rocky Linux","Debian")),
 ("Automation", ("Ansible","Python","Bash")),
 ("Containers", ("Docker","OpenShift","Kubernetes")),
 ("CI/CD and Git", ("GitLab","Jenkins","Gitea","GitHub Actions")),
 ("Data", ("PostgreSQL","Airflow","Redis")),
 ("Security and network", ("Nginx","Squid","TLS/PKI","LDAP / AD","Entra ID","Vault")),
 ("Cloud and virtual", ("GCP","Azure","AWS","VMware","Nutanix")),
 ("Monitoring", ("Zabbix","PRTG")),
]

TITLE = "Tobias Allmendinger – Linux, DevOps and Automation Engineer"
page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="Remote Linux, DevOps and automation engineer. Ansible, containers, CI/CD. Former Red Hat consultant, based in Thailand (UTC+7).">
<link rel="canonical" href="https://linkyrex.github.io/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://linkyrex.github.io/">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="I automate and run Linux infrastructure. Former Red Hat consultant, working remote from Thailand (UTC+7).">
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
  <nav aria-label="Sections"><a href="#work">Work</a><a href="#experience">Experience</a><a href="#skills">Skills</a><a href="#contact">Contact</a></nav>
  <button id="theme" type="button" aria-label="Switch colour theme" style="visibility:hidden">◐</button>
</header>
<main id="main" class="wrap">
<section class="hero">
  <img src="assets/photo.jpg" width="420" height="560" fetchpriority="high" alt="Portrait of Tobias Allmendinger">
  <div>
    <h1>Tobias Allmendinger</h1>
    <p class="role">Senior Linux, DevOps and Automation Engineer</p>
    <p>I automate and run Linux infrastructure.</p>
    {chips("Red Hat","Ansible","Docker","Kubernetes")}
    <p class="meta">Ex Red Hat · Remote, Thailand (UTC+7) · German, English</p>
    <ul class="actions">
      <li><a class="primary" href="assets/CV_Tobias_Allmendinger.pdf" download>Download CV</a></li>
      <li><a href="mailto:tobiall@hotmail.de">Email me</a></li>
      <li><a href="https://github.com/Linkyrex">{icon("GitHub")}GitHub</a></li>
      <li><a href="https://www.linkedin.com/in/tobiasallmendinger">LinkedIn</a></li>
    </ul>
  </div>
</section>

<section id="work" aria-labelledby="work-h">
  <h2 id="work-h">Selected work</h2>
  <div class="grid">{"".join(card(*w) for w in WORK)}</div>
  <p class="more">More: <a href="https://github.com/Linkyrex/youtube-unstick-safari">YouTube fix for Safari</a> · <a href="https://github.com/Linkyrex/firered-psp-extras">FireRed PSP extras</a> · <a href="https://github.com/Linkyrex/mh3-icon-swap">MH3 button plugin</a></p>
</section>

<section aria-labelledby="ai-h">
  <h2 id="ai-h">How I work with AI coding agents</h2>
  <ol class="steps"><li><b>1</b>Agent drafts</li><li><b>2</b>I review</li><li><b>3</b>I test on the real system</li></ol>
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
