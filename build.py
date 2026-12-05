#!/usr/bin/env python3
"""Génère une vraie page par rubrique à partir de index.html (la page d'accueil).

Chaque rubrique (Séoul, Beauraing, etc.) reçoit son dossier, avec son propre titre,
sa description et son adresse canonique pour Google. Le contenu reste le même fichier :
la rubrique affichée est choisie par l'attribut data-view de la balise <html>.

À relancer après chaque modification de index.html :  python3 build.py
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).parent
SITE = "https://www.jmj.be"

PAGES = [
    # dossier, data-page, titre, description
    ("seoul", "seoul",
     "JMJ 2027 à Séoul avec la délégation belge · JMJ Belgique",
     "Pars aux JMJ de Séoul avec Church4You : départ le 26 juillet 2027, retour le 9 août, "
     "pour les 18-35 ans. Programme, routes en Corée, prix (2 850 €) et inscription."),
    ("beauraing", "belgique",
     "JMJ 2027 en Belgique, à Beauraing · JMJ Belgique",
     "Vis les JMJ en Belgique du 3 au 8 août 2027 à Beauraing (Namur), au même moment que Séoul : "
     "semaine complète ou week-end final, pour les 16-35 ans, avec Church4You."),
    ("les-jmj", "les-jmj",
     "Les JMJ, c'est quoi ? Journées mondiales de la jeunesse · JMJ Belgique",
     "Les Journées mondiales de la jeunesse expliquées simplement : le plus grand rassemblement "
     "de jeunes au monde autour du pape, son déroulement et son histoire."),
    ("infos", "infos",
     "Infos pratiques JMJ 2027 : dates, paiement, passeport · JMJ Belgique",
     "Toutes les infos pour partir aux JMJ 2027 : dates clés, versements, âge, passeport, "
     "annulation et questions fréquentes."),
    ("jeux", "jeux",
     "Jeux pour préparer les JMJ de Séoul : coréen, carte, quiz · JMJ Belgique",
     "Apprends tes premiers mots de coréen, explore la carte de la Corée et teste tes connaissances "
     "sur les JMJ avant le départ."),
    ("contact", "contact",
     "Contact et réseaux · JMJ Belgique",
     "Rejoins la communauté WhatsApp des JMJ Belgique, suis-nous sur Instagram, Facebook et TikTok, "
     "ou écris-nous : jmjbelgique@gmail.com."),
]


def set_meta(doc, attr, key, value):
    pat = re.compile(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(key)))
    assert pat.search(doc), key
    return pat.sub(lambda m: m.group(1) + html.escape(value) + m.group(2), doc, count=1)


def build():
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    urls = [SITE + "/"]
    for folder, view, title, desc in PAGES:
        url = f"{SITE}/{folder}/"
        doc = home
        doc = re.sub(r"<html([^>]*)>", lambda m: f'<html{m.group(1)} data-view="{view}">', doc, count=1)
        doc = re.sub(r"<title>[^<]*</title>", f"<title>{html.escape(title)}</title>", doc, count=1)
        doc = set_meta(doc, "name", "description", desc)
        doc = set_meta(doc, "property", "og:title", title)
        doc = set_meta(doc, "property", "og:description", desc)
        doc = set_meta(doc, "property", "og:url", url)
        doc = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', doc, count=1)
        out = ROOT / folder / "index.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(doc, encoding="utf-8")
        urls.append(url)

    items = "\n".join(
        f"  <url><loc>{u}</loc><changefreq>weekly</changefreq><priority>{'1.0' if u == SITE + '/' else '0.8'}</priority></url>"
        for u in urls)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + items + "\n</urlset>\n",
        encoding="utf-8")
    print("\n".join(urls))


if __name__ == "__main__":
    build()
