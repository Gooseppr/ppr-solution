#!/usr/bin/env python3
"""Bibliothèque d'icônes des schémas (voir docs/CHARTE-SCHEMAS.md).

Chaque icône est dessinée dans un carré de 64 × 64, centrée sur (32, 32),
trait encre de 1,5 px, aplats blancs, un seul accent de couleur au plus.
Usage : python3 scripts/schemas/icones.py planche.html  (génère la planche de référence)
"""
import sys

INK = "#171717"; GREY = "#5C5B56"; IVORY = "#F8F7F3"; DEEP = "#EFEDE6"; MUTED = "#B7B7B2"
VER = "#F05B3F"; VER_INK = "#B8391F"; VER_TINT = "#FBE3DC"
WARN = "#8A5A00"; WARN_TINT = "#F6E7C4"; WARN_MARK = "#E0A21B"; OK = "#1E6B45"
S = f'stroke="{INK}" stroke-width="1.5" stroke-linejoin="round" stroke-linecap="round"'


def poste():
    return (f'<rect x="14" y="14" width="36" height="25" rx="5" fill="#fff" {S}/>'
            f'<rect x="18" y="18" width="28" height="17" rx="2.5" fill="{DEEP}"/>'
            f'<rect x="21" y="21" width="13" height="3" rx="1.5" fill="{MUTED}"/><rect x="21" y="27" width="18" height="3" rx="1.5" fill="{MUTED}"/>'
            f'<path d="M10 42H54V43a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4Z" fill="#fff" {S}/>')


def smartphone():
    return (f'<rect x="21" y="8" width="22" height="48" rx="6" fill="#fff" {S}/>'
            f'<rect x="24.5" y="14" width="15" height="34" rx="2" fill="{DEEP}"/>'
            f'<rect x="28" y="51" width="8" height="2" rx="1" fill="{INK}"/>')


def personne():
    return (f'<circle cx="32" cy="22" r="9" fill="#fff" {S}/>'
            f'<path d="M15 52a17 15 0 0 1 34 0Z" fill="#fff" {S}/>')


def visiteurs():
    return (f'<circle cx="22" cy="24" r="7" fill="{DEEP}" {S}/><path d="M9 48a13 12 0 0 1 26 0Z" fill="{DEEP}" {S}/>'
            f'<circle cx="40" cy="22" r="8" fill="#fff" {S}/><path d="M25 52a15 14 0 0 1 30 0Z" fill="#fff" {S}/>')


def administrateur():
    return (personne() +
            f'<circle cx="46" cy="44" r="8" fill="{VER_TINT}" stroke="{VER_INK}" stroke-width="1.5"/>'
            f'<path d="M46 40v8M42 44h8" stroke="{VER_INK}" stroke-width="1.5" stroke-linecap="round"/>')


def navigateur():
    return (f'<rect x="8" y="13" width="48" height="38" rx="6" fill="#fff" {S}/>'
            f'<path d="M8.8 22H55.2" stroke="{INK}" stroke-width="1.2"/>'
            f'<circle cx="14" cy="17.5" r="1.6" fill="{VER}"/><circle cx="19" cy="17.5" r="1.6" fill="{MUTED}"/><circle cx="24" cy="17.5" r="1.6" fill="{MUTED}"/>'
            f'<rect x="14" y="28" width="22" height="4" rx="2" fill="{MUTED}"/><rect x="14" y="36" width="34" height="4" rx="2" fill="{DEEP}"/><rect x="14" y="43" width="26" height="4" rx="2" fill="{DEEP}"/>')


def serveur(etat="ok"):
    fill, stroke, led = {"ok": ("#fff", INK, OK), "panne": (WARN_TINT, WARN, WARN_MARK)}[etat]
    out = f'<rect x="12" y="10" width="40" height="44" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
    for y in (16, 34):
        out += (f'<rect x="18" y="{y}" width="28" height="14" rx="3.5" fill="#fff" {S}/>'
                f'<circle cx="40" cy="{y + 7}" r="2.2" fill="{led}"/><rect x="22" y="{y + 5.5}" width="10" height="3" rx="1.5" fill="{MUTED}"/>')
    return out


def serveur_panne():
    return serveur("panne") + (f'<circle cx="51" cy="12" r="7" fill="{WARN_MARK}" stroke="{INK}" stroke-width="1.2"/>'
                               f'<text x="51" y="15.6" font-size="10" font-weight="600" text-anchor="middle" fill="{INK}" font-family="IBM Plex Mono, monospace">!</text>')


def base_de_donnees():
    return (f'<path d="M14 16v32c0 4.4 8 8 18 8s18-3.6 18-8V16" fill="#fff" {S}/>'
            f'<ellipse cx="32" cy="16" rx="18" ry="7" fill="{IVORY}" {S}/>'
            f'<path d="M14 27c0 4.4 8 8 18 8s18-3.6 18-8M14 38c0 4.4 8 8 18 8s18-3.6 18-8" fill="none" stroke="{MUTED}" stroke-width="1.3"/>')


def disque():
    return (f'<rect x="12" y="10" width="40" height="44" rx="6" fill="#fff" {S}/>'
            f'<circle cx="32" cy="29" r="12" fill="{IVORY}" {S}/><circle cx="32" cy="29" r="2.5" fill="{INK}"/>'
            f'<path d="M32 29 41 38" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>'
            f'<rect x="18" y="46" width="10" height="3" rx="1.5" fill="{MUTED}"/><circle cx="45" cy="47.5" r="1.8" fill="{OK}"/>')


def grappe_disques():
    out = f'<rect x="6" y="12" width="52" height="40" rx="8" fill="{IVORY}" {S}/>'
    for x in (12, 26, 40):
        out += (f'<rect x="{x}" y="18" width="12" height="28" rx="3" fill="#fff" {S}/>'
                f'<circle cx="{x + 6}" cy="40" r="1.6" fill="{OK}"/><rect x="{x + 3}" y="23" width="6" height="2.5" rx="1.2" fill="{MUTED}"/>')
    return out


def sauvegarde():
    return (f'<path d="M12 24h40v26a4 4 0 0 1-4 4H16a4 4 0 0 1-4-4Z" fill="#fff" {S}/>'
            f'<rect x="9" y="15" width="46" height="10" rx="3" fill="{IVORY}" {S}/>'
            f'<path d="M32 31v14M26 39l6 6 6-6" fill="none" stroke="{VER_INK}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')


def snapshot():
    return (f'<rect x="20" y="10" width="34" height="26" rx="4" fill="{DEEP}" {S}/>'
            f'<rect x="15" y="16" width="34" height="26" rx="4" fill="{IVORY}" {S}/>'
            f'<rect x="10" y="22" width="34" height="26" rx="4" fill="#fff" {S}/>'
            f'<circle cx="27" cy="35" r="7" fill="none" {S}/><path d="M27 31v4l3 2" fill="none" stroke="{VER_INK}" stroke-width="1.5" stroke-linecap="round"/>')


def replication():
    return (f'<rect x="6" y="18" width="20" height="28" rx="4" fill="#fff" {S}/>'
            f'<rect x="38" y="18" width="20" height="28" rx="4" fill="#fff" {S}/>'
            f'<rect x="10" y="24" width="12" height="3" rx="1.5" fill="{MUTED}"/><rect x="42" y="24" width="12" height="3" rx="1.5" fill="{MUTED}"/>'
            f'<path d="M27 28h9M33 25l3 3-3 3M37 37h-9M31 34l-3 3 3 3" fill="none" stroke="{VER_INK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')


def dns():
    return (f'<path d="M30 32 12 17M30 32 12 47M30 32h22" stroke="{INK}" stroke-width="1.4" fill="none"/>'
            f'<circle cx="12" cy="17" r="5" fill="#fff" {S}/><circle cx="12" cy="47" r="5" fill="#fff" {S}/>'
            f'<circle cx="52" cy="32" r="6" fill="{VER}" {S}/><circle cx="30" cy="32" r="10" fill="{IVORY}" {S}/>')


def internet():
    return (f'<circle cx="32" cy="32" r="22" fill="#fff" {S}/>'
            f'<ellipse cx="32" cy="32" rx="9" ry="22" fill="none" {S}/>'
            f'<path d="M10 32h44M14 21h36M14 43h36" fill="none" stroke="{INK}" stroke-width="1.3"/>')


def routeur():
    return (f'<circle cx="32" cy="32" r="20" fill="#fff" {S}/>'
            f'<path d="M32 15v12M28 19l4-4 4 4M32 49V37M28 45l4 4 4-4M15 32h12M19 28l-4 4 4 4M49 32H37M45 28l4 4-4 4" '
            f'fill="none" stroke="{INK}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>')


def switch():
    out = f'<rect x="6" y="22" width="52" height="20" rx="5" fill="#fff" {S}/>'
    for i, x in enumerate((12, 20, 28, 36, 44)):
        col = VER if i == 1 else OK
        out += f'<rect x="{x}" y="29" width="6" height="6" rx="1.2" fill="{IVORY}" stroke="{INK}" stroke-width="1"/><circle cx="{x + 3}" cy="38.5" r="1.1" fill="{col}"/>'
    out += f'<circle cx="53" cy="32" r="1.6" fill="{OK}"/>'
    return out


def pare_feu():
    out = f'<rect x="10" y="12" width="44" height="40" rx="5" fill="#fff" {S}/>'
    out += f'<path d="M10 25h44M10 39h44M24 12v13M40 12v13M17 25v14M32 25v14M47 25v14M24 39v13M40 39v13" fill="none" stroke="{INK}" stroke-width="1.3"/>'
    out += f'<path d="M32 25v14" stroke="{VER}" stroke-width="2.2"/>'
    return out


def cadenas():
    return (f'<rect x="16" y="28" width="32" height="24" rx="6" fill="#fff" {S}/>'
            f'<path d="M23 28v-7a9 9 0 0 1 18 0v7" fill="none" {S}/>'
            f'<circle cx="32" cy="38" r="3.5" fill="{VER}"/><path d="M32 41v5" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>')


def configuration():
    return (f'<rect x="8" y="12" width="48" height="40" rx="6" fill="#fff" {S}/>'
            f'<path d="M8 20.5V18a6 6 0 0 1 6-6h36a6 6 0 0 1 6 6v2.5Z" fill="{INK}"/>'
            f'<rect x="14" y="26" width="12" height="4" rx="2" fill="{INK}"/><rect x="30" y="26" width="20" height="4" rx="2" fill="{MUTED}"/>'
            f'<rect x="14" y="34" width="9" height="4" rx="2" fill="{INK}"/><rect x="27" y="34" width="16" height="4" rx="2" fill="{VER}"/>'
            f'<rect x="14" y="42" width="14" height="4" rx="2" fill="{INK}"/><rect x="32" y="42" width="12" height="4" rx="2" fill="{MUTED}"/>')


def messagerie():
    return (f'<rect x="8" y="16" width="48" height="32" rx="5" fill="#fff" {S}/>'
            f'<path d="M10 19l22 16 22-16" fill="none" {S}/>')


def cdn():
    return (internet() +
            f'<circle cx="17" cy="20" r="4.5" fill="{VER}" {S}/><circle cx="49" cy="24" r="4.5" fill="{VER}" {S}/><circle cx="36" cy="51" r="4.5" fill="{VER}" {S}/>')


def proxy():
    return (f'<rect x="8" y="18" width="48" height="28" rx="14" fill="{VER_TINT}" stroke="{VER_INK}" stroke-width="1.5"/>'
            f'<path d="M2 32h14M48 32h14" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M22 32h20M37 27l5 5-5 5" fill="none" stroke="{VER_INK}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>')


def load_balancer():
    return (f'<rect x="4" y="20" width="30" height="24" rx="12" fill="{VER_TINT}" stroke="{VER_INK}" stroke-width="1.5"/>'
            f'<path d="M34 28C44 28 44 14 56 14M34 32H56M34 36C44 36 44 50 56 50" fill="none" stroke="{INK}" stroke-width="1.5"/>'
            f'<circle cx="57" cy="14" r="3" fill="{INK}"/><circle cx="57" cy="32" r="3" fill="{INK}"/><circle cx="57" cy="50" r="3" fill="{INK}"/>')


def conteneur():
    return (f'<rect x="8" y="18" width="48" height="30" rx="4" fill="#fff" {S}/>'
            f'<path d="M16 22v22M24 22v22M32 22v22M40 22v22M48 22v22" stroke="{MUTED}" stroke-width="1.6"/>'
            f'<rect x="8" y="18" width="48" height="6" rx="3" fill="{IVORY}" {S}/>')


def machine_virtuelle():
    return (f'<rect x="8" y="10" width="48" height="44" rx="8" fill="{IVORY}" {S}/>'
            f'<rect x="15" y="17" width="34" height="14" rx="3.5" fill="#fff" {S}/><rect x="15" y="35" width="34" height="12" rx="3.5" fill="#fff" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 3"/>'
            f'<circle cx="43" cy="24" r="2" fill="{OK}"/>')


def hebergement():
    """Glyphe « hébergement » du site (environnement à modules)."""
    return (f'<rect x="6" y="12" width="52" height="40" rx="10" fill="{IVORY}" {S}/>'
            f'<rect x="13" y="20" width="38" height="9" rx="3.5" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
            f'<rect x="13" y="34" width="38" height="9" rx="3.5" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
            f'<circle cx="45" cy="38.5" r="2.4" fill="{VER}"/>')


# (nom, fonction, rôle, statut, articles)
CATALOGUE = [
    ("Personnes et appareils", [
        ("Poste de travail", poste, "Un utilisateur sur son ordinateur.", "utilisée", "Proxys, DNS, HTTPS"),
        ("Visiteurs", visiteurs, "Le public d'un site, plusieurs personnes.", "proposée", "Load balancer, visite d'un site"),
        ("Personne", personne, "Un acteur humain, sans appareil précis.", "proposée", "Toutes"),
        ("Administrateur", administrateur, "La personne qui gère l'infrastructure.", "proposée", "Sauvegarde, RAID"),
        ("Smartphone", smartphone, "Un visiteur sur mobile.", "proposée", "Visite d'un site"),
        ("Navigateur", navigateur, "Le logiciel qui affiche le site.", "proposée", "Visite d'un site, HTTPS"),
    ]),
    ("Serveurs et données", [
        ("Serveur", serveur, "Une machine qui fait tourner un service.", "utilisée", "Proxys, DNS, HTTPS"),
        ("Serveur en panne", serveur_panne, "Le même serveur, quand il est en cause.", "utilisée", "Load balancer, HTTPS"),
        ("Hébergement", hebergement, "L'environnement complet chez l'hébergeur (glyphe du site).", "proposée", "DNS, visite d'un site"),
        ("Machine virtuelle", machine_virtuelle, "Un serveur découpé en machines isolées.", "proposée", "Haute disponibilité"),
        ("Conteneur", conteneur, "Une application emballée avec ce qu'il lui faut.", "proposée", "Plus tard"),
        ("Base de données", base_de_donnees, "Là où le site range ses contenus.", "proposée", "Visite d'un site, sauvegarde"),
        ("Disque", disque, "Un support de stockage.", "proposée", "RAID"),
        ("Grappe de disques", grappe_disques, "Plusieurs disques travaillant ensemble.", "proposée", "RAID"),
        ("Sauvegarde", sauvegarde, "Une copie mise à l'abri, ailleurs.", "proposée", "Sauvegarde, snapshot, réplication"),
        ("Snapshot", snapshot, "Une photo de l'état d'un disque à un instant.", "proposée", "Sauvegarde, snapshot, réplication"),
        ("Réplication", replication, "Deux copies tenues à jour en continu.", "proposée", "Sauvegarde, snapshot, réplication"),
    ]),
    ("Réseau et intermédiaires", [
        ("Internet", internet, "Le réseau public, quand il faut le nommer.", "proposée", "Visite d'un site"),
        ("Serveur DNS", dns, "L'annuaire (glyphe DNS du site).", "proposée", "DNS"),
        ("Routeur", routeur, "Relie des réseaux entre eux.", "proposée", "VLAN, visite d'un site"),
        ("Switch", switch, "Relie les appareils d'un même réseau local.", "proposée", "VLAN"),
        ("Proxy", proxy, "Un intermédiaire (forward ou reverse proxy).", "utilisée en capsule", "Proxys, HTTPS"),
        ("Load balancer", load_balancer, "Un intermédiaire qui répartit.", "utilisée en capsule", "Load balancer"),
        ("CDN", cdn, "Des copies du site réparties dans le monde.", "proposée", "Plus tard"),
    ]),
    ("Sécurité et réglages", [
        ("Pare-feu", pare_feu, "Filtre ce qui entre et sort.", "proposée", "VLAN, Cloudflare"),
        ("Certificat HTTPS", cadenas, "Le chiffrement entre navigateur et serveur.", "proposée", "HTTPS"),
        ("Fichier de configuration", configuration, "Des réglages (fenêtre technique du site).", "proposée", "HTTPS"),
        ("Messagerie", messagerie, "Les emails du domaine.", "proposée", "DNS"),
    ]),
]


def icon_svg(fn, size=64):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="{size}" height="{size}" aria-hidden="true">{fn()}</svg>'


def planche(path):
    sections = []
    total = 0
    for titre, items in CATALOGUE:
        cards = []
        for nom, fn, role, statut, articles in items:
            total += 1
            cls = "used" if statut.startswith("utilisée") else "new"
            cards.append(f'<li class="card"><div class="tile">{icon_svg(fn, 72)}</div><div class="meta">'
                         f'<p class="name">{total}. {nom}</p><p class="role">{role}</p>'
                         f'<p class="foot"><span class="chip {cls}">{statut}</span><span class="use">{articles}</span></p></div></li>')
        sections.append(f'<section><h2>{titre}</h2><ul class="grid">{"".join(cards)}</ul></section>')
    html = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Planche des icônes</title>
<meta name="claude:search" content="Planche de référence des icônes des schémas pédagogiques : postes, visiteurs, serveurs, base de données, disques, sauvegarde, réseau, pare-feu et intermédiaires, chacune avec son rôle, son statut et les articles où elle sert. Cartes en grille sur fond ivoire, numérotées pour en parler facilement.">
<style>
:root{{color-scheme:light}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:{IVORY};color:{INK};font:16px/1.5 "IBM Plex Sans",system-ui,sans-serif}}
main{{max-width:1100px;margin:0 auto;padding:28px 16px 48px}}
h1{{font-size:28px;line-height:1.15;margin:0 0 6px}}
.intro{{color:{GREY};margin:0 0 8px;max-width:62ch}}
.rules{{color:{GREY};font-size:14px;margin:0 0 24px;max-width:70ch}}
h2{{font-size:18px;margin:28px 0 12px;padding-bottom:6px;border-bottom:1.5px solid {INK}}}
.grid{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:12px}}
.card{{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid #DCDAD3;border-radius:14px;padding:12px}}
.tile{{flex:none;width:88px;height:88px;display:grid;place-items:center;border-radius:12px;background:{IVORY};background-image:linear-gradient({DEEP} 1px,transparent 1px),linear-gradient(90deg,{DEEP} 1px,transparent 1px);background-size:11px 11px}}
.name{{margin:0;font-weight:600}}
.role{{margin:2px 0 6px;color:{GREY};font-size:14px;line-height:1.35}}
.foot{{margin:0;display:flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:12.5px;color:{GREY}}}
.chip{{border-radius:99px;padding:1px 8px;font-weight:600}}
.chip.used{{background:#DCEFE3;color:{OK}}}
.chip.new{{background:{VER_TINT};color:{VER_INK}}}
</style></head><body><main>
<h1>Planche des icônes des schémas</h1>
<p class="intro">Une icône par acteur, pour reconnaître d'un coup d'œil qui est qui. Les icônes « utilisées » sont déjà dans les schémas ; les autres sont des propositions, à garder, modifier ou retirer. Chaque carte est numérotée pour en parler facilement.</p>
<p class="rules">Règles communes : carré de 64 px, trait encre de 1,5 px, aplats blancs ou ivoire, un seul accent de couleur. Vermillon pour un intermédiaire ou une action, vert pour un état normal, ambre pour un problème.</p>
{"".join(sections)}
</main></body></html>'''
    open(path, "w").write(html)


if __name__ == "__main__":
    planche(sys.argv[1])
