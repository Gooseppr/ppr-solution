#!/usr/bin/env python3
"""Schémas pédagogiques des articles (voir docs/CHARTE-SCHEMAS.md). Usage : python3 scripts/schemas/gen_schemas.py assets/img/blog"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from icones import buste, hebergement  # noqa: E402

INK = "#171717"; GREY = "#5C5B56"; LINE = "#DCDAD3"; IVORY = "#F8F7F3"; DEEP = "#EFEDE6"
VER = "#F05B3F"; VER_INK = "#B8391F"; VER_TINT = "#FBE3DC"
WARN = "#8A5A00"; WARN_TINT = "#F6E7C4"; WARN_MARK = "#E0A21B"
OK = "#1E6B45"; STRONG = "#8A8983"
SANS = "IBM Plex Sans, Segoe UI, Helvetica, Arial, sans-serif"
MONO = "IBM Plex Mono, Menlo, Consolas, monospace"
W = 720


class Svg:
    def __init__(self, title, desc, h):
        self.h = h
        self.o = []
        w = self.o.append
        w(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-labelledby="t d" font-family="{SANS}">')
        w(f'<title id="t">{title}</title><desc id="d">{desc}</desc>')
        w('<defs>')
        w(f'<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="{DEEP}" stroke-width="1"/></pattern>')
        for mid, col in (("a", INK), ("ag", OK), ("aw", WARN)):
            w(f'<marker id="{mid}" viewBox="0 0 10 8" refX="10" refY="4" markerWidth="10" markerHeight="8" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 4L0 8Z" fill="{col}"/></marker>')
        w('</defs>')
        w(f'<rect width="{W}" height="{h}" rx="24" fill="{IVORY}"/>')
        w(f'<rect x="10" y="10" width="{W - 20}" height="{h - 20}" rx="16" fill="url(#grid)"/>')

    def add(self, s):
        self.o.append(s)

    def text(self, x, y, s, size=12, fill=INK, weight=None, anchor=None, mono=False):
        attrs = f'x="{x}" y="{y}" font-size="{size}" fill="{fill}"'
        if weight:
            attrs += f' font-weight="{weight}"'
        if anchor:
            attrs += f' text-anchor="{anchor}"'
        if mono:
            attrs += f' font-family="{MONO}"'
        self.add(f'<text {attrs}>{s}</text>')

    def header(self, eyebrow, title, sub):
        self.text(28, 42, f"&lt;{eyebrow}&gt;", 11.5, VER_INK, mono=True)
        self.text(28, 68, title, 19, weight=600)
        self.text(28, 88, sub, 12.5, GREY)

    def zone(self, x, w, title, sub, y=108, h=226):
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="#fff" fill-opacity="0.7" stroke="{STRONG}" stroke-width="1.2" stroke-dasharray="5 5"/>')
        self.text(x + 16, y + 24, title, 12.5, weight=600)
        self.text(x + 16, y + 40, sub, 10.5, GREY, mono=True)

    def laptop(self, cx, cy, name, ip):
        # La personne derrière son ordinateur, comme l'icône « Poste de travail » de la planche.
        self.add(buste(cx, cy - 66, 1.25))
        self.add(f'<rect x="{cx - 30}" y="{cy - 27}" width="60" height="40" rx="8" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        self.add(f'<rect x="{cx - 24}" y="{cy - 21}" width="48" height="28" rx="4" fill="{DEEP}"/>')
        self.add(f'<rect x="{cx - 18}" y="{cy - 15}" width="22" height="4" rx="2" fill="#B7B7B2"/><rect x="{cx - 18}" y="{cy - 7}" width="30" height="4" rx="2" fill="#B7B7B2"/>')
        self.add(f'<path d="M{cx - 34} {cy + 15}H{cx + 34}V{cy + 17}a5 5 0 0 1-5 5H{cx - 29}a5 5 0 0 1-5-5Z" fill="#fff" stroke="{INK}" stroke-width="1.5" stroke-linejoin="round"/>')
        self.add(f'<path d="M{cx - 8} {cy + 15}v1.5a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V{cy + 15}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
        self.text(cx, cy + 44, name, 12.5, weight=600, anchor="middle")
        if ip:
            self.text(cx, cy + 60, ip, 10.5, GREY, anchor="middle", mono=True)

    def capsule(self, x, cy, w, title, sub, h=76):
        self.add(f'<rect x="{x}" y="{cy - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{VER_TINT}" stroke="{VER_INK}" stroke-width="1.5"/>')
        self.text(x + w / 2, cy - 4, title, 13.5, weight=600, anchor="middle")
        self.text(x + w / 2, cy + 14, sub, 10.5, GREY, anchor="middle", mono=True)

    def box(self, x, cy, w, title, sub, h=64):
        self.add(f'<rect x="{x}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        self.text(x + w / 2, cy - 4, title, 13, weight=600, anchor="middle")
        self.text(x + w / 2, cy + 14, sub, 10.5, GREY, anchor="middle", mono=True)

    def icon_box(self, x, cy, w, glyph, name, sub, h=56):
        """Boîte avec une icône de la planche à gauche (64 px réduits à 40)."""
        self.add(f'<rect x="{x}" y="{cy - h / 2}" width="{w}" height="{h}" rx="12" fill="#fff" stroke="{INK}" stroke-width="1.5"/>')
        self.add(f'<g transform="translate({x + 8} {cy - 20}) scale(0.625)">{glyph()}</g>')
        self.text(x + 56, cy - 4, name, 12.5, weight=600)
        self.text(x + 56, cy + 13, sub, 10.5, GREY, mono=True)

    def server(self, x, cy, name, sub, down=False, w=132, h=56):
        y = cy - h / 2
        fill, stroke, led, subcol = (WARN_TINT, WARN, WARN_MARK, WARN) if down else ("#fff", INK, OK, GREY)
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        for dy in (9, 30):
            self.add(f'<rect x="{x + 10}" y="{y + dy}" width="28" height="16" rx="4" fill="#fff" stroke="{INK}" stroke-width="1.1"/>')
            self.add(f'<circle cx="{x + 32}" cy="{y + dy + 8}" r="2.3" fill="{led}"/>')
        self.text(x + 48, y + 24, name, 12.5, weight=600)
        self.text(x + 48, y + 41, sub, 10.5, subcol, mono=True)
        if down:
            self.add(f'<circle cx="{x + w - 4}" cy="{y + 4}" r="8" fill="{WARN_MARK}" stroke="{INK}" stroke-width="1.2"/>')
            self.text(x + w - 4, y + 8, "!", 11, weight=600, anchor="middle", mono=True)

    def arrow(self, d, color=INK, dashed=False):
        marker = {OK: "ag", WARN: "aw"}.get(color, "a")
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5"{dash} marker-end="url(#{marker})"/>')

    def tag(self, cx, cy, label, fill=INK):
        width = len(label) * 6.6 + 18
        self.add(f'<rect x="{cx - width / 2:.1f}" y="{cy - 11}" width="{width:.1f}" height="22" rx="11" fill="{fill}" stroke="{INK}" stroke-width="1.2"/>')
        self.text(cx, cy + 4, label, 11, "#fff", anchor="middle", mono=True)

    def badge(self, x, y, n):
        self.add(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="{VER_INK}" stroke-width="1.3"/>')
        self.text(x, y + 3.8, str(n), 11, VER_INK, weight=600, anchor="middle", mono=True)

    def steps(self, items, y0=356):
        self.add(f'<path d="M28 {y0 - 6}H{W - 28}" stroke="{LINE}" stroke-width="1"/>')
        for i, s in enumerate(items):
            y = y0 + 12 + i * 28
            self.badge(37, y, i + 1)
            self.text(56, y + 4, s, 12)

    def footer(self, s):
        self.text(28, self.h - 20, s, 10.5, GREY)

    def save(self, path):
        self.add('</svg>')
        open(path, "w").write("\n".join(self.o) + "\n")


NOTE = "Adresses d'exemple réservées à la documentation (RFC 5737)."
H = 380
CY = 226  # axe horizontal commun
RQ, RS = CY - 12, CY + 12  # requête au-dessus, réponse en dessous


def forward(path):
    s = Svg("Le forward proxy : il agit pour les postes d'un réseau",
            "Un poste du réseau privé d'une entreprise (10.0.0.12) envoie sa demande au forward proxy de l'entreprise. "
            "Le proxy la relaie sur Internet sous sa propre adresse publique (198.51.100.7). Le site visité ne voit que "
            "l'adresse du proxy, et lui renvoie la réponse, que le proxy transmet au poste.", H)
    s.header("forward-proxy", "Le forward proxy : il agit pour les postes d'un réseau",
             "Placé du côté des utilisateurs, il sort sur Internet à leur place.")
    s.zone(24, 396, "Réseau de l'entreprise", "adresses privées 10.0.0.x")
    s.zone(436, 260, "Internet", "adresses publiques")
    s.laptop(96, CY + 2, "Poste", "10.0.0.12")
    s.capsule(262, CY, 148, "Forward proxy", "198.51.100.7")
    s.box(566, CY, 116, "Site visité", "exemple.org")
    s.arrow(f"M128 {RQ}H{262 - 1}")
    s.arrow(f"M{410 + 1} {RQ}H{566 - 3}")
    s.arrow(f"M566 {RS}H{410 + 2}", OK, True)
    s.arrow(f"M262 {RS}H{130 + 4}", OK, True)
    s.tag(195, RQ, "de 10.0.0.12")
    s.tag(494, RQ, "de 198.51.100.7")
    s.tag(500, RS, "réponse", OK)
    s.text(336, CY + 62, "filtre, journalise,", 11, GREY, anchor="middle")
    s.text(336, CY + 77, "sort sous son adresse", 11, GREY, anchor="middle")
    s.text(624, CY + 54, "ne voit que", 11, GREY, anchor="middle")
    s.text(624, CY + 69, "198.51.100.7", 11, GREY, anchor="middle")
    s.badge(195, RQ - 24, 1)
    s.badge(500, RQ - 24, 2)
    s.badge(500, RS + 24, 3)
    s.footer(NOTE)
    s.save(path)


def reverse(path):
    s = Svg("Le reverse proxy : il agit pour un serveur",
            "Un visiteur demande votre-site.fr, qui pointe vers l'adresse publique du reverse proxy (203.0.113.10). "
            "Le reverse proxy reçoit la visite à la place du serveur, déchiffre HTTPS et transmet la demande au serveur "
            "sur le réseau privé (10.1.0.11). Le serveur n'est pas joignable directement depuis Internet. "
            "La réponse repasse par le reverse proxy.", H)
    s.header("reverse-proxy", "Le reverse proxy : il agit pour un serveur",
             "Placé devant le serveur, il reçoit les visiteurs à sa place.")
    s.zone(24, 252, "Internet", "adresses publiques")
    s.zone(292, 404, "Hébergement du site", "votre-site.fr → 203.0.113.10")
    s.laptop(96, CY + 2, "Visiteur", None)
    s.capsule(330, CY, 148, "Reverse proxy", "203.0.113.10")
    s.server(548, CY, "Serveur", "10.1.0.11")
    s.arrow(f"M128 {RQ}H{330 - 1}")
    s.arrow(f"M{478 + 1} {RQ}H{548 - 3}")
    s.arrow(f"M548 {RS}H{478 + 2}", OK, True)
    s.arrow(f"M330 {RS}H{130 + 4}", OK, True)
    s.tag(192, RQ, "votre-site.fr")
    s.tag(192, RS, "réponse", OK)
    s.text(404, CY + 62, "HTTPS déchiffré ici", 11, GREY, anchor="middle")
    s.text(614, CY + 50, "adresse privée,", 11, GREY, anchor="middle")
    s.text(614, CY + 65, "invisible depuis Internet", 11, GREY, anchor="middle")
    s.badge(192, RQ - 24, 1)
    s.badge(513, RQ - 24, 2)
    s.badge(192, RS + 24, 3)
    s.footer(NOTE)
    s.save(path)


def balancer(path):
    s = Svg("Le load balancer : un reverse proxy qui partage les visites",
            "Six visites arrivent à l'adresse du site, celle du load balancer. Il les distribue à tour de rôle entre "
            "les serveurs disponibles : le serveur A reçoit les visites 1, 3 et 5, le serveur B les visites 2, 4 et 6. "
            "Le serveur C a échoué au contrôle de santé : il est écarté et ne reçoit plus de visites.", H)
    s.header("load-balancer", "Le load balancer : un reverse proxy qui partage les visites",
             "Plusieurs serveurs identiques derrière une seule adresse.")
    s.zone(24, 176, "Internet", "adresses publiques")
    s.zone(216, 480, "Hébergement du site", "votre-site.fr → 203.0.113.10")
    s.laptop(96, CY + 2, "Visiteurs", None)
    s.capsule(262, CY, 150, "Load balancer", "203.0.113.10")
    s.server(536, 162, "Serveur A", "visites 1·3·5", w=148)
    s.server(536, CY, "Serveur B", "visites 2·4·6", w=148)
    s.server(536, 290, "Serveur C", "écarté", down=True, w=148)
    s.arrow(f"M128 {CY}H{262 - 1}")
    s.arrow(f"M412 {CY - 14}C470 {CY - 14} 474 162 533 162")
    s.arrow(f"M{412 + 1} {CY}H533")
    s.add(f'<path d="M412 {CY + 14}C470 {CY + 14} 474 290 533 290" fill="none" stroke="{WARN_MARK}" stroke-width="2" stroke-dasharray="4 5"/>')
    s.add(f'<circle cx="480" cy="262" r="8" fill="{WARN_TINT}" stroke="{WARN}" stroke-width="1.2"/>'
          f'<path d="m476.5 258.5 7 7m0-7-7 7" stroke="{WARN}" stroke-width="1.6" stroke-linecap="round"/>')
    s.tag(190, CY, "6 visites")
    s.text(337, CY + 62, "vérifie chaque serveur", 11, GREY, anchor="middle")
    s.text(337, CY + 77, "à intervalle régulier", 11, GREY, anchor="middle")
    s.badge(190, CY - 24, 1)
    s.badge(470, 168, 2)
    s.badge(506, 248, 3)
    s.footer(NOTE)
    s.save(path)




def dns(path):
    cy = 196
    s = Svg("La résolution DNS : comment le navigateur trouve votre site",
            "Le navigateur demande l'adresse de votre-site.fr au résolveur DNS de son fournisseur d'accès. "
            "Le résolveur interroge les serveurs racine et le registre du .fr, qui lui indiquent le serveur DNS du domaine. "
            "Ce serveur DNS répond 203.0.113.10. Le résolveur transmet la réponse au navigateur et la garde en mémoire. "
            "Le navigateur se connecte ensuite à l'hébergement, à l'adresse 203.0.113.10.", 400)
    s.header("resolution-dns", "La résolution DNS : comment le navigateur trouve votre site",
             "Avant d'afficher une page, le navigateur doit traduire le nom en adresse.")
    s.laptop(96, cy + 2, "Navigateur", None)
    s.capsule(272, cy, 140, "Résolveur DNS", "fournisseur d'accès")
    s.box(508, 150, 180, "Racine et registre .fr", "indiquent le bon DNS", h=56)
    s.box(508, 242, 180, "DNS du domaine", "répond 203.0.113.10", h=56)
    s.icon_box(508, 330, 180, hebergement, "Hébergement", "203.0.113.10")
    s.arrow(f"M128 {cy - 12}H271")
    s.arrow(f"M272 {cy + 12}H140", OK, True)
    s.tag(200, cy - 12, "votre-site.fr")
    s.tag(206, cy + 12, "203.0.113.10", OK)
    s.arrow("M412 190C462 190 458 156 505 156")
    s.arrow("M508 140C456 140 458 178 411 178", OK, True)
    s.arrow("M412 202C462 202 458 236 505 236")
    s.arrow("M508 252C456 252 458 214 411 214", OK, True)
    s.arrow("M96 254V318a12 12 0 0 0 12 12H505")
    s.tag(300, 330, "connexion à 203.0.113.10")
    s.badge(200, cy - 36, 1)
    s.badge(460, 126, 2)
    s.badge(460, 268, 3)
    s.badge(206, cy + 36, 4)
    s.badge(300, 306, 5)
    s.footer(NOTE)
    s.save(path)


def boucle(path):
    s = Svg("La boucle de redirection HTTPS entre Nginx et Apache",
            "Le visiteur arrive en HTTPS sur Nginx, qui possède le certificat. Nginx transmet la demande à Apache en HTTP, "
            "à l'intérieur du serveur. La règle du fichier .htaccess d'Apache voit une visite en HTTP et renvoie le visiteur "
            "vers l'adresse en HTTPS. Le navigateur revient en HTTPS sur Nginx, et tout recommence jusqu'au message "
            "ERR_TOO_MANY_REDIRECTS.", H)
    s.header("boucle-https", "La boucle de redirection : Nginx devant Apache",
             "La règle « rediriger vers HTTPS » est appliquée au mauvais étage.")
    s.zone(24, 200, "Internet", "visiteur en HTTPS")
    s.zone(240, 456, "Votre serveur", "Nginx devant Apache")
    s.laptop(96, CY + 2, "Visiteur", None)
    s.text(96, CY + 60, "ERR_TOO_MANY_REDIRECTS", 10, WARN, anchor="middle", mono=True)
    s.add(f'<path d="M60 {CY - 30}C50 {CY - 84} 142 {CY - 84} 132 {CY - 30}" fill="none" stroke="{WARN}" stroke-width="1.5" marker-end="url(#aw)"/>')
    s.capsule(290, CY, 140, "Nginx", "certificat HTTPS")
    s.server(548, CY, "Apache", ".htaccess", down=True)
    s.arrow(f"M128 {RQ}H289")
    s.arrow(f"M{430 + 1} {RQ}H545")
    s.arrow(f"M548 {RS}H{430 + 2}", WARN, True)
    s.arrow(f"M290 {RS}H{130 + 4}", WARN, True)
    s.tag(184, RQ, "https://")
    s.tag(486, RQ, "http://")
    s.tag(486, RS, "redirection", WARN)
    s.text(360, CY + 62, "reçoit en HTTPS,", 11, GREY, anchor="middle")
    s.text(360, CY + 77, "transmet en HTTP", 11, GREY, anchor="middle")
    s.text(614, CY + 50, "« pas en HTTPS ?", 11, WARN, anchor="middle")
    s.text(614, CY + 65, "alors rediriger »", 11, WARN, anchor="middle")
    s.badge(184, RQ - 24, 1)
    s.badge(486, RQ - 24, 2)
    s.badge(486, RS + 24, 3)
    s.badge(152, CY - 50, 4)
    s.footer("Le même mécanisme se produit avec Cloudflare réglé en mode « Flexible ».")
    s.save(path)


out = sys.argv[1]
os.makedirs(out, exist_ok=True)
forward(os.path.join(out, "forward-proxy.svg"))
reverse(os.path.join(out, "reverse-proxy.svg"))
balancer(os.path.join(out, "load-balancer.svg"))
dns(os.path.join(out, "resolution-dns.svg"))
boucle(os.path.join(out, "boucle-redirection-https.svg"))
