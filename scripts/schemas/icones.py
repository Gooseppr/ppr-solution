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
    """Une personne derrière son ordinateur portable (écran haut, socle à peine plus large)."""
    return (buste(32, 3, 0.8) +
            f'<rect x="15" y="25" width="34" height="24" rx="3" fill="#fff" {S}/>'
            f'<circle cx="32" cy="37" r="2" fill="{VER}"/>'
            f'<path d="M13 49H51V50.5a2.5 2.5 0 0 1-2.5 2.5h-33A2.5 2.5 0 0 1 13 50.5Z" fill="#fff" {S}/>')


def smartphone():
    return (f'<rect x="20" y="12" width="24" height="40" rx="6" fill="#fff" {S}/>'
            f'<rect x="23.5" y="17" width="17" height="27" rx="2" fill="{DEEP}"/>'
            f'<rect x="28" y="47" width="8" height="2" rx="1" fill="{INK}"/>')


def buste(cx=32, top=8, scale=1.0, fill="#fff"):
    """Personne : tête ronde, épaules arrondies séparées de la tête par un petit jour."""
    k = scale
    r = 10 * k
    hy = top + r
    sy = hy + r + 3 * k
    w = 21 * k
    bottom = sy + 19 * k
    return (f'<circle cx="{cx}" cy="{hy:.1f}" r="{r:.1f}" fill="{fill}" {S}/>'
            f'<path d="M{cx - w + 2 * k:.1f} {bottom:.1f}H{cx + w - 2 * k:.1f}a{3 * k:.1f} {3 * k:.1f} 0 0 0 {2 * k:.1f}-{3.5 * k:.1f}'
            f'C{cx + w:.1f} {sy + 4 * k:.1f} {cx + 10 * k:.1f} {sy:.1f} {cx + 6 * k:.1f} {sy:.1f}'
            f'H{cx - 6 * k:.1f}C{cx - 10 * k:.1f} {sy:.1f} {cx - w:.1f} {sy + 4 * k:.1f} {cx - w:.1f} {bottom - 3.5 * k:.1f}'
            f'a{3 * k:.1f} {3 * k:.1f} 0 0 0 {2 * k:.1f} {3.5 * k:.1f}Z" fill="{fill}" {S}/>')


def personne():
    return buste(32, 7, 1.0)


def visiteurs():
    return buste(22, 10, 0.75, DEEP) + buste(40, 11, 0.85)


def administrateur():
    """L'administrateur : un grand engrenage en arrière-plan, de la hauteur de la silhouette."""
    cx, cy, top, bottom = 32, 28, 7, 49
    r_out = (bottom - top) / 2
    r_body = r_out - 4
    teeth = "".join(f'<rect x="{cx - 3}" y="{top}" width="6" height="6" rx="1.2" fill="{VER_TINT}" stroke="{VER_INK}" stroke-width="1.3" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 45))
    gear = teeth + f'<circle cx="{cx}" cy="{cy}" r="{r_body}" fill="{VER_TINT}" stroke="{VER_INK}" stroke-width="1.3"/>'
    gear += "".join(f'<rect x="{cx - 2.2}" y="{top + 0.8}" width="4.4" height="6" fill="{VER_TINT}" transform="rotate({a} {cx} {cy})"/>' for a in range(0, 360, 45))
    return gear + buste(32, top, 1.0)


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


def facade(x, y, w, h=8):
    """Face avant d'un disque : bandeau gris clair, étiquette grise à gauche, voyant vert à droite."""
    return (f'<path d="M{x} {y}H{x + w}V{y + h - 3}a3 3 0 0 1-3 3H{x + 3}a3 3 0 0 1-3-3Z" fill="{DEEP}" {S}/>'
            f'<rect x="{x + 5}" y="{y + h / 2 - 1}" width="10" height="2" rx="1" fill="{MUTED}"/>'
            f'<circle cx="{x + w - 6}" cy="{y + h / 2}" r="1.6" fill="{OK}"/>')


def dessus(x, y, w, h):
    """Dessus d'un disque vu en légère perspective : capot et plateau."""
    cx, cy = x + w / 2, y + h / 2
    return (f'<path d="M{x} {y + h}V{y + 4}a4 4 0 0 1 4-4H{x + w - 4}a4 4 0 0 1 4 4V{y + h}Z" fill="#fff" {S}/>'
            f'<ellipse cx="{cx}" cy="{cy + 1}" rx="{w / 2 - 7}" ry="{h / 2 - 5}" fill="{IVORY}" {S}/>'
            f'<circle cx="{cx}" cy="{cy + 1}" r="2" fill="{INK}"/>'
            f'<path d="M{cx} {cy + 1}l{w / 5} {h / 6}" stroke="{INK}" stroke-width="1.4" stroke-linecap="round"/>')


def disque():
    """Un disque : le dessus avec son plateau, la face avant avec étiquette et voyant."""
    return dessus(12, 12, 40, 30) + facade(12, 42, 40, 10)


def grappe_disques():
    """Plusieurs disques empilés : le même disque, avec d'autres faces avant en dessous."""
    out = dessus(10, 6, 44, 24) + facade(10, 30, 44)
    for y in (38, 46):
        out += facade(10, y, 44)
    return out


def sauvegarde():
    """Sauvegarde : la disquette, symbole connu d'« enregistrer »."""
    return (f'<path d="M14 10H44L54 20V50a4 4 0 0 1-4 4H14a4 4 0 0 1-4-4V14a4 4 0 0 1 4-4Z" fill="#fff" {S}/>'
            f'<path d="M20 10V20a2 2 0 0 0 2 2H40a2 2 0 0 0 2-2V10" fill="{IVORY}" {S}/>'
            f'<rect x="33" y="13" width="4" height="6" rx="1" fill="{INK}"/>'
            f'<rect x="17" y="32" width="30" height="22" rx="2" fill="{IVORY}" {S}/>'
            f'<path d="M22 39H42M22 44H42M22 49H36" stroke="{MUTED}" stroke-width="1.5" stroke-linecap="round"/>')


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
    """Routeur : boîtier à antennes, voyants et ports."""
    out = "".join(f'<path d="M{x} 30V{y}" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>' for x, y in ((16, 10), (32, 6), (48, 10)))
    out += f'<rect x="6" y="30" width="52" height="20" rx="5" fill="#fff" {S}/>'
    out += "".join(f'<rect x="{x}" y="38" width="6" height="6" rx="1.2" fill="{IVORY}" stroke="{INK}" stroke-width="1"/>' for x in (12, 20, 28, 36))
    out += f'<circle cx="46" cy="41" r="1.8" fill="{OK}"/><circle cx="51" cy="41" r="1.8" fill="{VER}"/>'
    out += f'<path d="M16 50v3M48 50v3" stroke="{INK}" stroke-width="2" stroke-linecap="round"/>'
    return out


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
    """Conteneur maritime : montants de coin qui dépassent, nervures toutes identiques."""
    shape = "M6 16H12L14 18.5H50L52 16H58V48H52L50 45.5H14L12 48H6Z"
    out = f'<path d="{shape}" fill="#fff" {S} stroke-linejoin="round"/>'
    out += "".join(f'<path d="M{x} 24v16" stroke="{INK}" stroke-width="1.5" stroke-linecap="round"/>' for x in (14, 20, 26, 32, 38, 44, 50))
    return out


def machine_virtuelle():
    """La machine virtuelle elle-même : un ordinateur au contour pointillé (virtuel)."""
    return (f'<rect x="9" y="11" width="46" height="34" rx="6" fill="#fff" stroke="{INK}" stroke-width="1.5" stroke-dasharray="4 3"/>'
            f'<rect x="15" y="17" width="34" height="22" rx="3" fill="{DEEP}"/>'
            f'<text x="32" y="32.5" font-size="11" font-weight="600" text-anchor="middle" fill="{INK}" font-family="IBM Plex Mono, monospace">VM</text>'
            f'<path d="M26 45v5M38 45v5M20 52h24" fill="none" stroke="{INK}" stroke-width="1.5" stroke-dasharray="3 2.5" stroke-linecap="round"/>')


def hebergement():
    """Hébergement web : environnement allégé, nuage au-dessus."""
    return (f'<path d="M22 24a7 7 0 0 1 1-13.9A10 10 0 0 1 42 12a6 6 0 0 1 2 12Z" fill="#fff" {S}/>'
            f'<path d="M32 24v6" stroke="{INK}" stroke-width="1.5" stroke-dasharray="2 2"/>'
            f'<rect x="10" y="30" width="44" height="24" rx="7" fill="{IVORY}" {S}/>'
            f'<rect x="16" y="36" width="32" height="5" rx="2.5" fill="#fff" stroke="{INK}" stroke-width="1.1"/>'
            f'<rect x="16" y="44" width="32" height="5" rx="2.5" fill="#fff" stroke="{INK}" stroke-width="1.1"/>'
            f'<circle cx="43" cy="46.5" r="1.8" fill="{VER}"/>')


# (nom, fonction, rôle, statut, articles)
CATALOGUE = [
    ("Personnes et appareils", [
        ("Poste de travail", poste, "Un utilisateur sur son ordinateur.", "revue", "Proxys, DNS, HTTPS"),
        ("Visiteurs", visiteurs, "Le public d'un site, plusieurs personnes.", "validée", "Load balancer, visite d'un site"),
        ("Personne", personne, "Un acteur humain, sans appareil précis.", "validée", "Toutes"),
        ("Administrateur", administrateur, "La personne qui gère l'infrastructure.", "revue", "Sauvegarde, RAID"),
        ("Smartphone", smartphone, "Un visiteur sur mobile.", "validée", "Visite d'un site"),
        ("Navigateur", navigateur, "Le logiciel qui affiche le site.", "validée", "Visite d'un site, HTTPS"),
    ]),
    ("Serveurs et données", [
        ("Serveur", serveur, "Une machine qui fait tourner un service.", "validée", "Proxys, DNS, HTTPS"),
        ("Serveur en panne", serveur_panne, "Le même serveur, quand il est en cause.", "utilisée", "Load balancer, HTTPS"),
        ("Hébergement", hebergement, "L'environnement complet chez l'hébergeur (glyphe du site).", "validée", "DNS, visite d'un site"),
        ("Machine virtuelle", machine_virtuelle, "Un serveur découpé en machines isolées.", "validée", "Haute disponibilité"),
        ("Conteneur", conteneur, "Une application emballée avec ce qu'il lui faut.", "validée", "Plus tard"),
        ("Base de données", base_de_donnees, "Là où le site range ses contenus.", "validée", "Visite d'un site, sauvegarde"),
        ("Disque", disque, "Un support de stockage.", "validée", "RAID"),
        ("Grappe de disques", grappe_disques, "Plusieurs disques travaillant ensemble.", "validée", "RAID"),
        ("Sauvegarde", sauvegarde, "Une copie mise à l'abri, ailleurs.", "revue", "Sauvegarde, snapshot, réplication"),
        ("Snapshot", snapshot, "Une photo de l'état d'un disque à un instant.", "validée", "Sauvegarde, snapshot, réplication"),
        ("Réplication", replication, "Deux copies tenues à jour en continu.", "validée", "Sauvegarde, snapshot, réplication"),
    ]),
    ("Réseau et intermédiaires", [
        ("Internet", internet, "Le réseau public, quand il faut le nommer.", "proposée", "Visite d'un site"),
        ("Serveur DNS", dns, "L'annuaire (glyphe DNS du site).", "proposée", "DNS"),
        ("Routeur", routeur, "Relie des réseaux entre eux.", "validée", "VLAN, visite d'un site"),
        ("Switch", switch, "Relie les appareils d'un même réseau local.", "validée", "VLAN"),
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
            cls = {"validée": "used", "revue": "rev"}.get(statut, "used" if statut.startswith("utilisée") else "new")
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
.chip.rev{{background:{WARN_TINT};color:{WARN}}}
</style></head><body><main>
<h1>Planche des icônes des schémas</h1>
<p class="intro">Une icône par acteur, pour reconnaître d'un coup d'œil qui est qui. « validée » : retenue. « revue » : redessinée après tes retours, à revoir. « proposée » : pas encore commentée. Chaque carte est numérotée pour en parler facilement.</p>
<p class="rules">Règles communes : carré de 64 px, trait encre de 1,5 px, aplats blancs ou ivoire, un seul accent de couleur. Vermillon pour un intermédiaire ou une action, vert pour un état normal, ambre pour un problème.</p>
{"".join(sections)}
</main></body></html>'''
    open(path, "w").write(html)


if __name__ == "__main__":
    planche(sys.argv[1])
