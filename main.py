# -*- coding: utf-8 -*-
"""
Ma Communauté - gestion complète (Kivy + KivyMD 1.2.0)
Connexion initiale : admin / admin123 (changement obligatoire à la 1re connexion)
"""
import os, shutil, sqlite3, hashlib, webbrowser, unicodedata, base64, mimetypes, html as H
from datetime import date, datetime, timedelta
from kivy.config import Config
from kivy.utils import platform
if platform in ("win", "linux", "macosx"):
    Config.set("graphics", "width", "460"); Config.set("graphics", "height", "860"); Config.set("graphics", "resizable", "0")
    Config.set("input", "mouse", "mouse,disable_multitouch")
import kivymd
from kivy.base import ExceptionHandler, ExceptionManager
from kivy.uix.behaviors import ButtonBehavior
from kivy.clock import Clock
from kivy.core.text import Label as CoreLabel
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, Rectangle, RoundedRectangle
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.uix.image import Image
from kivy.uix.screenmanager import NoTransition
from kivy.uix.widget import Widget
from kivy.utils import platform
from kivymd.app import MDApp
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFlatButton, MDRaisedButton, MDFillRoundFlatButton, MDFillRoundFlatIconButton, MDRectangleFlatIconButton, MDIconButton, MDFloatingActionButton
from kivymd.uix.card import MDCard
from kivymd.uix.dialog import MDDialog
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.label import MDLabel, MDIcon
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.pickers import MDDatePicker
from kivymd.uix.relativelayout import MDRelativeLayout
from kivymd.uix.screen import MDScreen
from kivymd.uix.scrollview import MDScrollView
from kivymd.uix.selectioncontrol import MDCheckbox
from kivymd.uix.snackbar import MDSnackbar
from kivymd.uix.textfield import MDTextField

BG = (.953, .957, .969, 1); PRIM = (.443, .294, .404, 1); NAVY = (.27, .16, .24, 1); ACC = (.004, .494, .518, 1)
CHIP = (.92, .93, .94, 1); WHITE = (1, 1, 1, 1); RED = (.86, .2, .27, 1); GREY = (.45, .47, .5, 1)
CARD = WHITE; LINE = (.91, .92, .94, 1); SURF = WHITE; STYLE = "Light"
TXT = (.11, .13, .17, 1); TXT2 = (.42, .45, .5, 1); GREEN = (.09, .64, .34, 1); AMBER = (.93, .58, .05, 1)
PAL = [(.443, .294, .404, 1), (.004, .494, .518, 1), (.96, .6, .1, 1), (.16, .65, .27, 1), (.86, .2, .27, 1), (.2, .55, .85, 1)]
DEV2 = DEV3 = ["FC", "USD"]
MOIS = ["Jan", "Fév", "Mar", "Avr", "Mai", "Juin", "Juil", "Août", "Sep", "Oct", "Nov", "Déc"]
JOURS = ["Lun.", "Mar.", "Mer.", "Jeu.", "Ven.", "Sam.", "Dim."]
JNOMS = ["Dimanche", "Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi"]
PERIODS = ["Toutes", "7 derniers jours", "Ce mois", "Cette année"]
DEFAULTS = {"theme": "Ciel", "nom": "Église Locale Sion/LEMBA", "slogan": "Foi · Unité · Service", "devise": "FC", "entete1": "Église du Christ au Congo",
            "entete2": "5ème Communauté des Églises Libres de Pentecôte en Afrique", "depart": "Département de la jeunesse",
            "ville": "Kinshasa", "signataire": "", "logo": ""}
APP = None; DB = None; VER = [0]

THEMES = {
    "Ciel": dict(style="Light", pal="LightBlue", PRIM=(.008, .533, .82, 1), ACC=(0, .72, .62, 1), NAVY=(.02, .2, .42, 1), BG=(.94, .97, 1, 1), CARD=(1, 1, 1, 1),
                 LINE=(.87, .91, .96, 1), TXT=(.1, .15, .21, 1), TXT2=(.4, .46, .54, 1), GREY=(.45, .5, .56, 1), CHIP=(.89, .94, .98, 1)),
    "Violet": dict(style="Light", pal="Purple", PRIM=(.443, .294, .404, 1), ACC=(.004, .494, .518, 1), NAVY=(.27, .16, .24, 1), BG=(.953, .957, .969, 1), CARD=(1, 1, 1, 1),
                   LINE=(.91, .92, .94, 1), TXT=(.11, .13, .17, 1), TXT2=(.42, .45, .5, 1), GREY=(.45, .47, .5, 1), CHIP=(.92, .93, .94, 1)),
    "Forêt": dict(style="Light", pal="Green", PRIM=(.11, .45, .33, 1), ACC=(.95, .6, .1, 1), NAVY=(.06, .25, .19, 1), BG=(.945, .968, .955, 1), CARD=(1, 1, 1, 1),
                  LINE=(.88, .93, .9, 1), TXT=(.1, .16, .13, 1), TXT2=(.4, .47, .43, 1), GREY=(.45, .5, .47, 1), CHIP=(.9, .94, .92, 1)),
    "Sombre": dict(style="Dark", pal="DeepPurple", PRIM=(.5, .4, .8, 1), ACC=(.2, .8, .75, 1), NAVY=(.07, .06, .12, 1), BG=(.075, .08, .1, 1), CARD=(.125, .13, .16, 1),
                   LINE=(.2, .21, .26, 1), TXT=(.93, .94, .96, 1), TXT2=(.62, .65, .7, 1), GREY=(.62, .65, .7, 1), CHIP=(.17, .18, .22, 1)),
}

def apply_theme(name):
    t = THEMES.get(name) or THEMES["Ciel"]; g = globals()
    for k in ("PRIM", "ACC", "NAVY", "BG", "CARD", "LINE", "TXT", "TXT2", "GREY", "CHIP"): g[k] = t[k]
    g["SURF"] = t["CARD"]; g["STYLE"] = t["style"]; g["PAL"] = [t["PRIM"], t["ACC"], AMBER, GREEN, RED, (.2, .55, .85, 1)]
    if APP: APP.theme_cls.theme_style = t["style"]; APP.theme_cls.primary_palette = t["pal"]

def hexc(c): return "#%02x%02x%02x" % tuple(int(x * 255) for x in c[:3])

apply_theme("Ciel")

class ErrHandler(ExceptionHandler):
    def handle_exception(self, inst):
        import traceback
        try:
            with open(os.path.join(APP.user_data_dir if APP else ".", "erreurs.log"), "a", encoding="utf-8") as f:
                f.write(f"\n--- {datetime.now()} ---\n{traceback.format_exc()}")
            toast("Erreur : " + str(inst)[:110])
        except Exception: pass
        return ExceptionManager.PASS

ExceptionManager.add_handler(ErrHandler())

# ================================================================= base de données
def hp(p): return hashlib.sha256(("eglise#" + p).encode()).hexdigest()

def q(sql, a=(), one=False, commit=False):
    c = DB.execute(sql, a)
    if commit: DB.commit(); VER[0] += 1; return c.lastrowid
    r = c.fetchall(); return (r[0] if r else None) if one else r

def s(sql, a=()): return q(sql, a, one=True)[0] or 0

def cfg(k):
    r = q("SELECT v FROM settings WHERE k=?", (k,), one=True); return r[0] if r else DEFAULTS.get(k, "")

def setcfg(k, v): q("INSERT OR REPLACE INTO settings(k,v) VALUES(?,?)", (k, v), commit=True)

def init_db(path):
    global DB
    DB = sqlite3.connect(path); DB.row_factory = sqlite3.Row
    DB.executescript("""
    CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT UNIQUE, password_hash TEXT, role TEXT DEFAULT 'utilisateur', blocked INT DEFAULT 0, attempts INT DEFAULT 0, must_change INT DEFAULT 1);
    CREATE TABLE IF NOT EXISTS members(id INTEGER PRIMARY KEY, nom, postnom, prenom, sexe, fonction, telephone, commune, quartier, avenue, created TEXT DEFAULT (date('now')));
    CREATE TABLE IF NOT EXISTS types_activite(id INTEGER PRIMARY KEY, nom TEXT UNIQUE);
    CREATE TABLE IF NOT EXISTS motifs_cotisation(id INTEGER PRIMARY KEY, nom TEXT UNIQUE, montant REAL, devise TEXT);
    CREATE TABLE IF NOT EXISTS motifs_depense(id INTEGER PRIMARY KEY, nom TEXT UNIQUE, montant REAL, devise TEXT);
    CREATE TABLE IF NOT EXISTS contributions(id INTEGER PRIMARY KEY, member_id INT, motif_id INT, montant REAL, devise TEXT, date TEXT);
    CREATE TABLE IF NOT EXISTS depenses(id INTEGER PRIMARY KEY, montant REAL, devise TEXT, date TEXT, motif TEXT);
    CREATE TABLE IF NOT EXISTS activites(id INTEGER PRIMARY KEY, date TEXT, type TEXT, participants INT, visiteurs INT, devise TEXT, offrande REAL, dime REAL, action_grace REAL, officiant_id INT, predicateur_id INT);
    CREATE TABLE IF NOT EXISTS evenements(id INTEGER PRIMARY KEY, titre TEXT, date TEXT, debut TEXT, fin TEXT, lieu TEXT, statut TEXT DEFAULT 'Ouvert');
    CREATE TABLE IF NOT EXISTS communiques(id INTEGER PRIMARY KEY, titre TEXT, contenu TEXT, categorie TEXT, date TEXT, statut TEXT DEFAULT 'Publié');
    CREATE TABLE IF NOT EXISTS programme(id INTEGER PRIMARY KEY, jour TEXT, debut TEXT, fin TEXT, titre TEXT, lieu TEXT);
    CREATE TABLE IF NOT EXISTS settings(k TEXT PRIMARY KEY, v TEXT);
    """)
    try: DB.execute("ALTER TABLE activites ADD COLUMN theme TEXT"); DB.commit()
    except sqlite3.OperationalError: pass
    DB.executescript("PRAGMA synchronous=NORMAL; CREATE INDEX IF NOT EXISTS ix_c1 ON contributions(member_id,motif_id,devise); "
                     "CREATE INDEX IF NOT EXISTS ix_c2 ON contributions(date); CREATE INDEX IF NOT EXISTS ix_d ON depenses(date); "
                     "CREATE INDEX IF NOT EXISTS ix_a ON activites(date); CREATE INDEX IF NOT EXISTS ix_e ON evenements(date);")
    if not q("SELECT 1 FROM users", one=True):
        q("INSERT INTO users(username,password_hash,role,must_change) VALUES('admin',?,'admin',1)", (hp("admin123"),), commit=True)
        for t in ("Culte dominical", "Réunion de prière", "Étude biblique"): q("INSERT INTO types_activite(nom) VALUES(?)", (t,), commit=True)
        for r in (("Dimanche", "09:00", "12:00", "Culte dominical", "Temple central"), ("Mardi", "18:00", "19:30", "Réunion de prière", "Temple central"),
                  ("Mercredi", "18:00", "19:30", "Étude biblique", "Salle 1")):
            q("INSERT INTO programme(jour,debut,fin,titre,lieu) VALUES(?,?,?,?,?)", r, commit=True)

def caisse(d, upto="9999-12-31"):
    a = (d, upto)
    return (s("SELECT SUM(montant) FROM contributions WHERE devise=? AND date<=?", a)
            + s("SELECT SUM(offrande+dime+action_grace) FROM activites WHERE devise=? AND date<=?", a)
            - s("SELECT SUM(montant) FROM depenses WHERE devise=? AND date<=?", a))

def month_range(off=0):
    t = date.today(); y = t.year + (t.month - 1 + off) // 12; m = (t.month - 1 + off) % 12 + 1
    return date(y, m, 1).isoformat(), (date(y + (m == 12), m % 12 + 1, 1) - timedelta(1)).isoformat()

# ================================================================= utilitaires UI
def fmt(x): return f"{(x or 0):,.0f}".replace(",", " ")
def short(v): a = abs(v); return f"{v/1e6:.1f}M" if a >= 1e6 else f"{v/1e3:.0f}k" if a >= 1e3 else f"{v:.0f}"
def fr_date(d): return f"{JOURS[d.weekday()]} {d.day} {MOIS[d.month - 1].lower()}. {d.year}"
def fr_short(t):
    try: d = date.fromisoformat(t); return f"{d.day} {MOIS[d.month - 1].lower()}. {d.year}"
    except Exception: return t or ""

def toast(t):
    MDSnackbar(MDLabel(text=t, theme_text_color="Custom", text_color=WHITE), y=dp(24), pos_hint={"center_x": .5},
               size_hint_x=None, width=min(dp(400), Window.width * .92)).open()

def tint(c, a=.14): return tuple(SURF[i] * (1 - a) + a * c[i] for i in range(3)) + (1,)

def T(text, style="Body2", col=None, fit=False, **kw):
    kw["adaptive_size" if fit else "adaptive_height"] = True
    return MDLabel(text=text, font_style=style, theme_text_color="Custom", text_color=col or TXT, **kw)

def pill(txt, col):
    p = MDBoxLayout(adaptive_size=True, padding=(dp(8), dp(2)), radius=[dp(10)], md_bg_color=tint(col)); p.add_widget(T(txt, "Caption", col, fit=True)); return p

def card(**kw):
    return MDCard(orientation="vertical", padding=dp(14), spacing=dp(4), radius=[dp(14)], line_color=LINE, line_width=1,
                  md_bg_color=CARD, elevation=0, adaptive_height=True, **kw)

def ico(i, sz=None):
    return MDIcon(icon=i, halign="center", valign="middle", theme_text_color="Custom", text_color=WHITE)

def lab(t, col=WHITE, st="Caption"):
    return MDLabel(text=t, halign="center", valign="middle", font_style=st, theme_text_color="Custom", text_color=col)

def badge(w, col, rad=22, sz=44, **kw):
    c = MDBoxLayout(size_hint=(None, None), size=(dp(sz), dp(sz)), radius=[dp(rad)], md_bg_color=col, **kw); c.add_widget(w); return c

class TapBox(ButtonBehavior, MDBoxLayout):
    pass

def pick_date(w, cb=None):
    d = MDDatePicker(); d.bind(on_save=lambda i, v, r: (setattr(w, "text", str(v)), cb and cb(str(v)))); d.open()

def pick_choice(w, opts, cb=None):
    def sel(v, l): w.text = str(l); menu.dismiss(); cb and cb(v)
    menu = MDDropdownMenu(caller=w, width_mult=4, items=[{"viewclass": "OneLineListItem", "text": str(l), "on_release": lambda v=v, l=l: sel(v, l)} for v, l in opts])
    menu.open()

def ro_field(hint, text, action):
    f = MDTextField(hint_text=hint, text=text, readonly=True, mode="rectangle")
    f.bind(on_focus=lambda i, fo: fo and (action(i), setattr(i, "focus", False))); return f

def outdir(sub=""):
    d = APP.user_data_dir
    if platform == "android":
        try:
            from android.storage import primary_external_storage_path
            d = os.path.join(primary_external_storage_path(), "Download")
        except Exception: pass
    d = os.path.join(d, sub) if sub else d; os.makedirs(d, exist_ok=True); return d

JLONG = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
MOISF = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre", "Novembre", "Décembre"]

def esc(x): return H.escape(str(x if x is not None else ""))

def jdate(t):
    try: d = date.fromisoformat(t); return f"{JLONG[d.weekday()]}, {d:%d/%m/%Y}"
    except Exception: return t or ""

def per_words(d1, d2):
    a, b = date.fromisoformat(d1), date.fromisoformat(d2)
    if a.day == 1 and a.year == b.year and a.month == b.month and (b + timedelta(1)).day == 1:
        return f"le mois de {MOISF[a.month - 1]} {a.year}", f"du mois de {MOISF[a.month - 1]} {a.year}"
    if a == date(a.year, 1, 1) and b == date(a.year, 12, 31): return f"l'année {a.year}", f"de l'année {a.year}"
    return f"la période du {a:%d/%m/%Y} au {b:%d/%m/%Y}", f"du {a:%d/%m/%Y} au {b:%d/%m/%Y}"

def logo_path():
    p = cfg("logo"); return p if p and os.path.exists(p) else None

def header_html():
    p = logo_path(); img = ""
    if p:
        with open(p, "rb") as f: img = "<img class='lg' src='data:%s;base64,%s'>" % (mimetypes.guess_type(p)[0] or "image/png", base64.b64encode(f.read()).decode())
    return ("<table class='hd'><tr><td class='l'>" + img + "</td><td class='c'>" +
            f"<i>{esc(cfg('entete1'))}</i><br><i>{esc(cfg('entete2'))}</i><br><i>{esc(cfg('nom'))}</i><br><b><u>{esc(cfg('depart'))}</u></b>" +
            "</td><td class='l'></td></tr></table><div class='band'></div>")

def header_card():
    c = card(); c.orientation = "horizontal"; c.spacing = dp(10); p = logo_path()
    if p: c.add_widget(Image(source=p, size_hint=(None, None), size=(dp(56), dp(56)), pos_hint={"center_y": .5}))
    c.add_widget(MDLabel(text=f"[i]{cfg('entete1')}\n{cfg('entete2')}\n{cfg('nom')}[/i]\n[b][u]{cfg('depart')}[/u][/b]", markup=True,
                         halign="center", font_style="Caption", adaptive_height=True, pos_hint={"center_y": .5}))
    return c

def html_table(h, rows):
    return ("<table class='d'><tr>" + "".join(f"<th>{esc(x)}</th>" for x in h) + "</tr>" +
            "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows) + "</table>")

CSS = ("body{font-family:Cambria,Georgia,'Times New Roman',serif;margin:28px 40px;font-size:15px;color:#111}"
       ".hd{width:100%;border:0;border-collapse:collapse}.hd td{border:0;padding:0;vertical-align:middle}.hd .l{width:130px}.lg{max-height:105px;max-width:125px}"
       ".hd .c{text-align:center;font-size:17px;line-height:1.4}.band{height:12px;background:#4472A8;margin:8px -40px 26px}"
       "h1.t{text-align:center;font-size:20px;text-decoration:underline;margin:30px 0 22px}h2{font-size:16px;margin:22px 0 8px}"
       "table.d{border-collapse:collapse;width:100%;margin:8px 0 16px}table.d th{background:#2F5597;color:#fff;text-align:left;padding:5px 8px}"
       "table.d td{border:1px solid #333;padding:5px 8px}.sig{text-align:right;margin-top:40px;line-height:1.7}@page{margin:12mm}")

def print_html(title, body):
    page = (f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{header_html()}"
            f"<h1 class='t'>{esc(title)}</h1>{body}<script>window.print()</script></body></html>")
    f_ = os.path.join(outdir(), f"impression_{datetime.now():%Y%m%d_%H%M%S}.html")
    with open(f_, "w", encoding="utf-8") as f: f.write(page)
    try: webbrowser.open("file://" + f_)
    except Exception: pass
    toast("Fichier prêt : " + f_)

def print_report(kind, d1, d2, sections, divers="", nb="", verset=""):
    body = ""
    for i, (t, h, rows, *x) in enumerate(sections, 1):
        sfx = "" if t.endswith(":") else " :"
        body += f"<h2>{i}. {esc(t)}{sfx}</h2>"
        if x and x[0]: body += f"<p>{esc(x[0])}</p>"
        body += html_table(h, rows)
    txt = ""
    if kind == "activites":
        r = q("SELECT COUNT(*) n,IFNULL(AVG(participants),0) a FROM activites WHERE date BETWEEN ? AND ? AND participants>0", (d1, d2), one=True)
        if r["n"]: txt = f"Participation moyenne de {r['a']:.0f} personnes sur {r['n']} réunion(s) durant la période."
    if txt or divers or nb or verset:
        body += f"<h2>{len(sections) + 1}. Divers</h2>"
        for t in (txt, divers):
            if t: body += f"<p>{esc(t)}</p>"
        if nb: body += f"<p><b><u>N.B</u> :</b> <i>{esc(nb)}</i></p>"
        if verset: body += f"<p>{esc(verset)}</p>"
    body += (f"<div class='sig'>Fait à {esc(cfg('ville'))} le {date.today():%d/%m/%Y}<br><b><u>Pour le comité :</u></b><br>"
             f"<b>{esc(cfg('signataire'))}</b></div>")
    print_html(f"{RT[kind]} {per_words(d1, d2)[1]}", body)

def period_start(o):
    t = date.today()
    return {"7 derniers jours": t - timedelta(7), "Ce mois": date(t.year, t.month, 1), "Cette année": date(t.year, 1, 1)}.get(o)

# ================================================================= configuration des entités
def F(n, l, k="text", o=None): return dict(n=n, l=l, k=k, o=o)

def cot_line(r):
    return (r["membre"], r["motif"], f"{fr_short(r['date'])}" + (f" • cumul {fmt(r['paye'])}/{fmt(r['cible'])} {r['cdev']}" if r["cible"] else ""))

def cot_right(r):
    tg = ("Soldé", GREEN) if r["cible"] and r["paye"] >= r["cible"] else (f"Reste {fmt(r['cible'] - r['paye'])}", AMBER) if r["cible"] else (None, None)
    return (f"+{fmt(r['montant'])} {r['devise']}", GREEN, tg[0], tg[1])

def stat_right(r):
    return (None, None, r["statut"], {"Ouvert": GREEN, "Publié": GREEN, "Clôturé": GREY, "Brouillon": AMBER, "Annulé": RED}.get(r["statut"], GREY))

def dep_hook(v, i):
    old = q("SELECT montant FROM depenses WHERE id=? AND devise=?", (i, v["devise"]), one=True) if i else None
    dispo = caisse(v["devise"]) + (old[0] if old else 0)
    if v["montant"] > dispo: return f"Caisse insuffisante : {fmt(dispo)} {v['devise']} disponibles"

def user_hook(v, i):
    pw = v.pop("password", "")
    if pw: v["password_hash"] = hp(pw); v["must_change"] = 1
    elif not i: return "Mot de passe obligatoire"

MEM = "SELECT id,nom||' '||postnom FROM members ORDER BY nom"
EVF = [F("titre", "Titre"), F("date", "Date", "date"), F("debut", "Heure de début (HH:MM)"), F("fin", "Heure de fin (HH:MM)"),
       F("lieu", "Lieu"), F("statut", "Statut", "choice", ["Ouvert", "Clôturé", "Annulé"])]
EVL = lambda r: (r["titre"], f"{fr_short(r['date'])} • {r['debut']} à {r['fin']}", r["lieu"])

ENT = {
    "members": dict(title="Membres", new="Nouveau membre", table="members", order="nom", av="ini", imp=True,
        sql="SELECT * FROM members", search=["nom", "postnom", "prenom", "commune", "quartier", "telephone"], req=["nom", "prenom", "telephone", "commune", "quartier"],
        flt=[("Commune", "commune", None), ("Quartier", "quartier", None), ("Tous", "sexe", ["M", "F"])],
        fields=[F("nom", "Nom"), F("postnom", "Postnom"), F("prenom", "Prénom"), F("sexe", "Sexe", "choice", ["M", "F"]), F("fonction", "Fonction"),
                F("telephone", "Téléphone"), F("commune", "Commune"), F("quartier", "Quartier"), F("avenue", "Avenue / N°")],
        line=lambda r: (f"{r['nom']} {r['postnom']}", r["prenom"], f"{r['commune']} / {r['quartier']}", f"{r['telephone']} • {r['fonction']}")),
    "activites": dict(title="Activités", new="Nouvelle activité", table="activites", order="date DESC, id DESC", icon="church",
        sql="""SELECT a.*,IFNULL((SELECT nom||' '||postnom FROM members WHERE id=a.officiant_id),'-') AS officiant,
               IFNULL((SELECT nom||' '||postnom FROM members WHERE id=a.predicateur_id),'-') AS predicateur FROM activites a""",
        search=["type", "theme", "date", "officiant", "predicateur"], req=["type"],
        flt=[("Type", "type", None), ("Période", "date", "P"), ("Toutes", "devise", DEV3)],
        fields=[F("date", "Date", "date"), F("type", "Type d'activité", "sqltxt", "SELECT nom,nom FROM types_activite ORDER BY nom"), F("theme", "Thème"),
                F("participants", "Nombre de participants", "int"), F("visiteurs", "Nombre de visiteurs", "int"), F("devise", "Devise", "choice", DEV3),
                F("offrande", "Offrandes", "num"), F("dime", "Dîme", "num"), F("action_grace", "Action de grâce", "num"),
                F("officiant_id", "Membre qui a officié", "sql", MEM), F("predicateur_id", "Membre qui a prêché", "sql", MEM)],
        line=lambda r: (r["type"] + (f" — {r['theme']}" if r["theme"] else ""), f"{fr_short(r['date'])} • {r['participants']} participants • {r['visiteurs']} visiteurs",
                        f"Dîme {fmt(r['dime'])} • Action de grâce {fmt(r['action_grace'])}",
                        f"Officiant : {r['officiant']} • Prédicateur : {r['predicateur']}"),
        right=lambda r: (f"+{fmt(r['offrande'])} {r['devise']}", GREEN, f"{r['participants']} pers.", ACC)),
    "contributions": dict(title="Cotisations", new="Nouvelle cotisation", table="contributions", order="date DESC, id DESC", av="ini",
        sql="""SELECT c.id,c.montant,c.devise,c.date,IFNULL(m.nom||' '||m.postnom,'(membre supprimé)') AS membre,
               IFNULL(mo.nom,'(motif supprimé)') AS motif,IFNULL(mo.montant,0) AS cible,IFNULL(mo.devise,c.devise) AS cdev,
               (SELECT IFNULL(SUM(x.montant),0) FROM contributions x WHERE x.member_id=c.member_id AND x.motif_id=c.motif_id
                AND x.devise=IFNULL(mo.devise,c.devise)) AS paye
               FROM contributions c LEFT JOIN members m ON m.id=c.member_id LEFT JOIN motifs_cotisation mo ON mo.id=c.motif_id""",
        search=["membre", "motif", "date"], req=["member_id", "motif_id", "montant"],
        flt=[("Motif", "motif", None), ("Période", "date", "P"), ("Toutes", "devise", DEV2)],
        fields=[F("member_id", "Contribuant", "sql", MEM),
                F("motif_id", "Motif", "sql", "SELECT id,nom||' ('||montant||' '||devise||')' FROM motifs_cotisation ORDER BY nom"),
                F("montant", "Montant (acompte)", "num"), F("devise", "Devise", "choice", DEV2), F("date", "Date", "date")],
        line=cot_line, right=cot_right),
    "depenses": dict(title="Dépenses", new="Nouvelle dépense", table="depenses", order="date DESC, id DESC", icon="cash-minus",
        sql="SELECT * FROM depenses", search=["motif", "date", "devise"], req=["montant", "motif"], hook=dep_hook,
        flt=[("Motif", "motif", None), ("Période", "date", "P"), ("Toutes", "devise", DEV2)],
        header=lambda: "[b]Caisse disponible[/b]\n" + "   •   ".join(f"{fmt(caisse(d))} {d}" for d in DEV3),
        fields=[F("montant", "Montant", "num"), F("devise", "Devise", "choice", DEV2), F("date", "Date", "date"),
                F("motif", "Motif", "sqltxt", "SELECT nom,nom FROM motifs_depense ORDER BY nom")],
        line=lambda r: (r["motif"], fr_short(r["date"])), right=lambda r: (f"-{fmt(r['montant'])} {r['devise']}", RED, None, None)),
    "evenements": dict(title="Événements", new="Nouvel événement", table="evenements", order="date DESC", av="date",
        sql="SELECT * FROM evenements", search=["titre", "lieu", "date"], req=["titre", "date"],
        flt=[("Période", "date", "P"), ("Lieu", "lieu", None), ("Tous", "statut", ["Ouvert", "Clôturé", "Annulé"])], fields=EVF, line=EVL, right=stat_right),
    "communiques": dict(title="Communiqués", new="Nouveau communiqué", table="communiques", order="date DESC", icon="bullhorn",
        sql="SELECT * FROM communiques", search=["titre", "contenu", "categorie"], req=["titre", "contenu"],
        flt=[("Catégorie", "categorie", None), ("Période", "date", "P"), ("Tous", "statut", ["Publié", "Brouillon"])],
        fields=[F("titre", "Titre"), F("categorie", "Catégorie", "choice", ["Général", "Travaux", "Événement", "Action sociale"]),
                F("date", "Date", "date"), F("statut", "Statut", "choice", ["Publié", "Brouillon"]), F("contenu", "Contenu")],
        line=lambda r: (r["titre"], r["contenu"][:90], f"{fr_short(r['date'])} • {r['categorie']}"), right=stat_right),
    "programme": dict(title="Programme hebdomadaire", new="Nouveau programme", table="programme", av="jour",
        order="instr('DimancheLundiMardiMercrediJeudiVendrediSamedi',jour), debut",
        sql="SELECT * FROM programme", search=["titre", "jour", "lieu"], req=["jour", "titre"],
        fields=[F("jour", "Jour", "choice", JNOMS), F("debut", "Heure de début (HH:MM)"), F("fin", "Heure de fin (HH:MM)"), F("titre", "Titre"), F("lieu", "Lieu")],
        line=lambda r: (r["titre"], f"{r['debut']} - {r['fin']}", r["lieu"])),
    "programme_mois": dict(title="Programme mensuel", new="Nouvel événement", table="evenements", order="date", av="date",
        sql=lambda: "SELECT * FROM evenements WHERE date BETWEEN '%s' AND '%s'" % month_range(0),
        search=["titre", "lieu"], req=["titre", "date"], fields=EVF, line=EVL),
    "users": dict(title="Utilisateurs", new="Nouvel utilisateur", table="users", order="username", av="ini",
        sql="SELECT id,username,role,blocked,attempts FROM users", search=["username", "role"], req=["username"], hook=user_hook,
        fields=[F("username", "Nom d'utilisateur"), F("password", "Mot de passe (vide = inchangé)", "pwd"), F("role", "Rôle", "choice", ["admin", "utilisateur"])],
        line=lambda r: (r["username"], f"Rôle : {r['role']}"), right=lambda r: (None, None, "Bloqué" if r["blocked"] else "Actif", RED if r["blocked"] else GREEN),
        extra=lambda r: [("Débloquer" if r["blocked"] else "Bloquer", "toggle_block")],
        guard=lambda i: "Vous ne pouvez pas supprimer votre propre compte" if q("SELECT username FROM users WHERE id=?", (i,), one=True)[0] == APP.user else None),
    "types_activite": dict(title="Types d'activités", new="Nouveau type", table="types_activite", order="nom", icon="shape",
        sql="SELECT * FROM types_activite", search=["nom"], req=["nom"], fields=[F("nom", "Type d'activité")], line=lambda r: (r["nom"],)),
    "motifs_cotisation": dict(title="Motifs de cotisation", new="Nouveau motif", table="motifs_cotisation", order="nom", icon="tag",
        sql="SELECT * FROM motifs_cotisation", search=["nom"], req=["nom", "montant"],
        fields=[F("nom", "Motif"), F("montant", "Montant fixé", "num"), F("devise", "Devise", "choice", DEV2)],
        line=lambda r: (r["nom"], f"{fmt(r['montant'])} {r['devise']}")),
    "motifs_depense": dict(title="Motifs de dépenses", new="Nouveau motif", table="motifs_depense", order="nom", icon="tag-outline",
        sql="SELECT * FROM motifs_depense", search=["nom"], req=["nom"],
        fields=[F("nom", "Motif"), F("montant", "Montant prévu", "num"), F("devise", "Devise", "choice", DEV2)],
        line=lambda r: (r["nom"], f"{fmt(r['montant'])} {r['devise']}")),
}

# ================================================================= écran liste générique (CRUD)
class ListScreen(MDScreen):
    def __init__(self, keys, **kw):
        super().__init__(**kw); self.md_bg_color = BG; self.keys = keys; self.key = keys[0]; self.rows = []; self.fv = {}; self.ready = False; self.ver = -1; self.limit = 30; self._deb = None
        root = MDBoxLayout(orientation="vertical", padding=(dp(14), dp(8), dp(14), 0), spacing=dp(6)); self.add_widget(root)
        self.tabsv = MDScrollView(do_scroll_y=False, size_hint_y=None, height=0)
        self.tabs = MDBoxLayout(adaptive_width=True, spacing=dp(6), size_hint_y=None, height=dp(44)); self.tabsv.add_widget(self.tabs); root.add_widget(self.tabsv)
        top = MDBoxLayout(size_hint_y=None, height=dp(60), spacing=dp(4))
        self.search = MDTextField(hint_text="Rechercher…", icon_left="magnify", mode="rectangle"); self.search.bind(text=self.on_search)
        top.add_widget(self.search); top.add_widget(MDIconButton(icon="printer-outline", pos_hint={"center_y": .55}, on_release=self.imprimer)); root.add_widget(top)
        self.fsv = MDScrollView(do_scroll_y=False, size_hint_y=None, height=dp(44))
        self.fbar = MDBoxLayout(adaptive_width=True, spacing=dp(6), size_hint_y=None, height=dp(40)); self.fsv.add_widget(self.fbar); root.add_widget(self.fsv)
        self.count = MDLabel(text="", font_style="Caption", theme_text_color="Secondary", size_hint_y=None, height=dp(18)); root.add_widget(self.count)
        sv = MDScrollView(); self.box = MDBoxLayout(orientation="vertical", spacing=dp(10), adaptive_height=True, padding=(0, 0, 0, dp(90)))
        sv.add_widget(self.box); root.add_widget(sv)
        self.add_widget(MDFloatingActionButton(icon="plus", md_bg_color=ACC, pos_hint={"right": .95, "y": .03}, on_release=lambda x: self.open_form()))

    def on_pre_enter(self, *a):
        if not self.ready: self.ready = True; self.switch(self.key)
        elif self.ver != VER[0]: self.refresh()

    def on_search(self, *a):
        if self._deb: self._deb.cancel()
        self._deb = Clock.schedule_once(self.refresh, .25)

    def switch(self, k):
        self.key = k; self.fv = {}; E = ENT[k]; self.search.hint_text = f"Rechercher ({E['title'].lower()})…"
        self.tabsv.height = dp(48) if len(self.keys) > 1 else 0
        self.tabs.clear_widgets()
        if len(self.keys) > 1:
            for x in self.keys:
                self.tabs.add_widget((MDRaisedButton if x == k else MDFlatButton)(text=ENT[x]["title"].upper(), md_bg_color=PRIM, on_release=lambda b, x=x: self.switch(x)))
        self.chips(); self.refresh()

    def chips(self):
        E = ENT[self.key]; self.fbar.clear_widgets(); self.fsv.height = dp(44) if E.get("flt") else 0
        for lab_, col, opts in E.get("flt", []):
            on = bool(self.fv.get(lab_))
            b = MDRaisedButton(text=(self.fv.get(lab_) or lab_) + "  ▾", md_bg_color=tint(PRIM, .16) if on else CARD, theme_text_color="Custom", text_color=PRIM if on else TXT2, elevation=0)
            b.bind(on_release=lambda w, l=lab_, c=col, o=opts: self.pick_f(w, l, c, o)); self.fbar.add_widget(b)

    def pick_f(self, w, lab_, col, opts):
        E = ENT[self.key]
        if opts == "P": o = PERIODS
        elif opts: o = ["Tous"] + list(opts)
        else:
            base = E["sql"]() if callable(E["sql"]) else E["sql"]
            o = ["Tous"] + [str(r[0]) for r in q(f"SELECT DISTINCT {col} FROM ({base}) WHERE {col}<>'' ORDER BY 1")]
        def cb(v): self.fv[lab_] = None if v in ("Tous", "Toutes") else v; self.chips(); self.refresh()
        pick_choice(w, [(x, x) for x in o], cb)

    def refresh(self, *a):
        E = ENT[self.key]; t = self.search.text.strip(); cl, args = [], []
        if t: cl.append("(" + " OR ".join(f"{c} LIKE ?" for c in E["search"]) + ")"); args += [f"%{t}%"] * len(E["search"])
        for lab_, col, opts in E.get("flt", []):
            v = self.fv.get(lab_)
            if not v: continue
            if opts == "P":
                st = period_start(v)
                if st: cl.append(f"{col}>=?"); args.append(st.isoformat())
            else: cl.append(f"{col}=?"); args.append(v)
        base = E["sql"]() if callable(E["sql"]) else E["sql"]
        self.rows = q(f"SELECT * FROM ({base})" + (" WHERE " + " AND ".join(cl) if cl else "") + f" ORDER BY {E['order']}", args)
        self.ver = VER[0]; self.limit = 30; self.render()

    def render(self):
        E = ENT[self.key]; self.box.clear_widgets()
        for r in self.rows[:self.limit]: self.box.add_widget(self.row(r, E))
        n = len(self.rows); self.count.text = f"{n} élément(s)"
        if not n:
            e = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(6), padding=(0, dp(48), 0, 0))
            e.add_widget(MDIcon(icon="inbox-outline", halign="center", theme_text_color="Custom", text_color=tint(PRIM, .5), font_size="56sp", size_hint_y=None, height=dp(64)))
            e.add_widget(T("Aucun élément", "Subtitle1", TXT2, halign="center")); e.add_widget(T("Appuyez sur + pour en ajouter.", "Caption", TXT2, halign="center")); self.box.add_widget(e)
        if n > self.limit: self.box.add_widget(MDFlatButton(text=f"VOIR PLUS ({n - self.limit} restants)", pos_hint={"center_x": .5}, on_release=self.more))

    def more(self, *a): self.limit += 30; self.render()

    def avatar(self, r, E, a):
        av = E.get("av"); col = PAL[sum(map(ord, a)) % len(PAL)]; bg = tint(col); kw = {"pos_hint": {"center_y": .5}}
        if av == "ini": return badge(lab("".join(x[0] for x in a.split()[:2]).upper(), col, "Subtitle2"), bg, **kw)
        if av == "jour": return badge(lab(r["jour"][:3].upper(), col), bg, 12, **kw)
        if av == "date":
            try: d = date.fromisoformat(r["date"]); txt = f"{MOIS[d.month - 1][:3].upper()}\n{d.day}"
            except Exception: txt = "?"
            return badge(lab(txt, col), bg, 12, **kw)
        return badge(MDIcon(icon=E["icon"], halign="center", valign="middle", theme_text_color="Custom", text_color=col), bg, **kw)

    def row(self, r, E):
        i = r["id"]; ls = E["line"](r)
        c = TapBox(orientation="horizontal", spacing=dp(10), padding=(dp(12), dp(10), dp(2), dp(10)), adaptive_height=True, md_bg_color=CARD,
                   radius=[dp(14)], line_color=LINE, line_width=1, on_release=lambda x: self.open_form(i))
        L = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(1), pos_hint={"center_y": .5})
        L.add_widget(T(ls[0], "Subtitle1"))
        for t in ls[1:]:
            if t: L.add_widget(T(t, "Caption", TXT2))
        c.add_widget(self.avatar(r, E, ls[0])); c.add_widget(L)
        if "right" in E:
            am, ac, tg, tc = E["right"](r)
            R = MDBoxLayout(orientation="vertical", adaptive_size=True, spacing=dp(4), pos_hint={"center_y": .5})
            if am: R.add_widget(T(am, "Subtitle2", ac, fit=True, pos_hint={"right": 1}))
            if tg:
                pl = pill(tg, tc); pl.pos_hint = {"right": 1}; R.add_widget(pl)
            c.add_widget(R)
        c.add_widget(MDIconButton(icon="dots-vertical", theme_icon_color="Custom", icon_color=TXT2, pos_hint={"center_y": .5},
                                  on_release=lambda w: self.more_menu(w, i, r, E)))
        return c

    def more_menu(self, w, i, r, E):
        acts = [("Modifier", lambda: self.open_form(i))] + [(lb, lambda n=n: getattr(self, n)(i)) for lb, n in (E["extra"](r) if "extra" in E else [])] + [("Supprimer", lambda: self.ask_delete(i))]
        m = MDDropdownMenu(caller=w, width_mult=3, items=[{"viewclass": "OneLineListItem", "text": t, "on_release": lambda f=f: (m.dismiss(), f())} for t, f in acts]); m.open()

    # --- fenêtre modale (création / modification / import Excel)
    def open_form(self, rid=None):
        E = ENT[self.key]
        cur = dict(q(f"SELECT * FROM {E['table']} WHERE id=?", (rid,), one=True)) if rid else {}
        self.vals, self.w = {}, {}
        box = MDBoxLayout(orientation="vertical", spacing=dp(10), adaptive_height=True, padding=(0, dp(8), 0, 0))
        if "header" in E: box.add_widget(MDLabel(text=E["header"](), markup=True, adaptive_height=True, theme_text_color="Custom", text_color=PRIM))
        for f in E["fields"]:
            n, k = f["n"], f["k"]; v = cur.get(n); v = "" if v is None else v; hint = f["l"] + (" *" if n in E.get("req", []) else "")
            if k == "date" and v == "": v = date.today().isoformat()
            if k in ("choice", "date", "sql", "sqltxt"):
                opts = ([(x, x) for x in f["o"]] if k == "choice" else [(r[0], r[1]) for r in q(f["o"])] if k in ("sql", "sqltxt") else None)
                self.vals[n] = v if v != "" else None
                act = (lambda w, n=n: pick_date(w, lambda x, n=n: self.vals.__setitem__(n, x))) if k == "date" else \
                      (lambda w, n=n, o=opts: pick_choice(w, o, lambda x, n=n: self.vals.__setitem__(n, x)))
                w = ro_field(hint, str(dict(opts).get(v, "") if opts else v), act)
            else:
                w = MDTextField(hint_text=hint, text=("%g" % v if isinstance(v, float) else str(v)), mode="rectangle",
                                password=(k == "pwd"), input_filter={"num": "float", "int": "int"}.get(k))
            self.w[n] = w; box.add_widget(w)
        imp = MDBoxLayout(orientation="vertical", spacing=dp(12), adaptive_height=True, padding=(0, dp(12), 0, 0))
        imp.add_widget(MDLabel(text="Fichier .xlsx avec une ligne d'en-tête :\nnom, postnom, prénom, sexe, fonction, téléphone, commune, quartier, avenue",
                               theme_text_color="Secondary", adaptive_height=True))
        imp.add_widget(MDFillRoundFlatIconButton(text="CHOISIR UN FICHIER EXCEL", icon="file-excel", md_bg_color=(.1, .55, .3, 1), on_release=lambda x: self.import_xlsx()))
        holder = MDBoxLayout(orientation="vertical", adaptive_height=True)
        def show(m): holder.clear_widgets(); holder.add_widget(box if m else imp)
        show(True)
        sv = MDScrollView(size_hint_y=None, height=min(dp(420), Window.height * .55)); sv.add_widget(holder)
        content = MDBoxLayout(orientation="vertical", size_hint_y=None, height=sv.height + (dp(48) if E.get("imp") else 0))
        if E.get("imp"):
            tb = MDBoxLayout(size_hint_y=None, height=dp(48), spacing=dp(6))
            tb.add_widget(MDFlatButton(text="SAISIE MANUELLE", on_release=lambda x: show(True)))
            tb.add_widget(MDFlatButton(text="IMPORTER EXCEL", on_release=lambda x: show(False))); content.add_widget(tb)
        content.add_widget(sv)
        self.dlg = MDDialog(title="Modifier" if rid else E["new"], type="custom", content_cls=content, buttons=[
            MDFlatButton(text="ANNULER", on_release=lambda x: self.dlg.dismiss()),
            MDRaisedButton(text="ENREGISTRER", md_bg_color=PRIM, on_release=lambda x: self.save(rid))]); self.dlg.open()

    def save(self, rid):
        E = ENT[self.key]; v = {}
        for f in E["fields"]:
            n, k = f["n"], f["k"]
            if k in ("choice", "date", "sql", "sqltxt"): v[n] = self.vals.get(n)
            else:
                t = self.w[n].text.strip(); v[n] = float(t or 0) if k == "num" else int(t or 0) if k == "int" else t
        if any(v.get(n) in ("", None, 0) for n in E.get("req", [])): return toast("Veuillez remplir les champs obligatoires (*)")
        err = E["hook"](v, rid) if "hook" in E else None
        if err: return toast(err)
        try:
            if rid: q(f"UPDATE {E['table']} SET {','.join(k + '=?' for k in v)} WHERE id=?", [*v.values(), rid], commit=True)
            else: q(f"INSERT INTO {E['table']}({','.join(v)}) VALUES({','.join('?' * len(v))})", list(v.values()), commit=True)
        except sqlite3.IntegrityError: return toast("Cet enregistrement existe déjà")
        self.dlg.dismiss(); self.refresh()

    def ask_delete(self, rid):
        E = ENT[self.key]; err = E["guard"](rid) if "guard" in E else None
        if err: return toast(err)
        dlg = MDDialog(title="Supprimer cet élément ?", text="Cette action est définitive.", buttons=[
            MDFlatButton(text="ANNULER", on_release=lambda x: dlg.dismiss()),
            MDRaisedButton(text="SUPPRIMER", md_bg_color=RED, on_release=lambda x: (
                q(f"DELETE FROM {E['table']} WHERE id=?", (rid,), commit=True), dlg.dismiss(), self.refresh()))]); dlg.open()

    def toggle_block(self, i):
        u = q("SELECT * FROM users WHERE id=?", (i,), one=True)
        if u["username"] == APP.user: return toast("Action impossible sur votre propre compte")
        q("UPDATE users SET blocked=?,attempts=0 WHERE id=?", (0 if u["blocked"] else 1, i), commit=True); self.refresh()

    def import_xlsx(self):
        from plyer import filechooser
        filechooser.open_file(filters=[["Excel", "*.xlsx"]], on_selection=lambda sel: sel and Clock.schedule_once(lambda dt: self._imp(sel[0]), 0))

    def _imp(self, path):
        from openpyxl import load_workbook
        def norm(h):
            h = "".join(c for c in unicodedata.normalize("NFD", str(h or "")).lower() if c.isalpha() and ord(c) < 128)
            return "avenue" if h.startswith("avenue") else h
        try:
            rows = list(load_workbook(path, read_only=True, data_only=True).active.iter_rows(values_only=True))
            hdr = [norm(h) for h in rows[0]]; names = [f["n"] for f in ENT["members"]["fields"]]; n = 0
            for r in rows[1:]:
                d = {h: str(c).strip() for h, c in zip(hdr, r) if h in names and c is not None}
                if d.get("nom"): q(f"INSERT INTO members({','.join(d)}) VALUES({','.join('?' * len(d))})", list(d.values()), commit=True); n += 1
            toast(f"{n} membre(s) importé(s)"); self.dlg.dismiss(); self.refresh()
        except Exception as e: toast("Import impossible : " + str(e))

    def imprimer(self, *a):
        E = ENT[self.key]; t = self.search.text.strip(); n = max(len(E["line"](r)) for r in self.rows) if self.rows else 1
        rows = [(i + 1, *(list(E["line"](r)) + [""] * n)[:n]) for i, r in enumerate(self.rows)]
        print_html(E["title"] + (f" — filtre : {t}" if t else ""), html_table(["#"] + [f"Info {k + 1}" for k in range(n)], rows))

# ================================================================= écrans de menu (Rapports / Administration)
class MenuScreen(MDScreen):
    def __init__(self, items, **kw):
        super().__init__(**kw); self.md_bg_color = BG
        sv = MDScrollView(); b = MDBoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8), adaptive_height=True)
        for i, (icon, t, sub, tg) in enumerate(items):
            c = TapBox(orientation="horizontal", spacing=dp(12), padding=dp(12), adaptive_height=True, md_bg_color=CARD, radius=[dp(14)], line_color=LINE, line_width=1)
            tx = MDBoxLayout(orientation="vertical", adaptive_height=True, pos_hint={"center_y": .5})
            tx.add_widget(MDLabel(text=t, font_style="Subtitle1", adaptive_height=True))
            tx.add_widget(MDLabel(text=sub, font_style="Caption", theme_text_color="Secondary", adaptive_height=True))
            c.add_widget(badge(MDIcon(icon=icon, halign="center", valign="middle", theme_text_color="Custom", text_color=PAL[i % len(PAL)]), tint(PAL[i % len(PAL)]), 12, pos_hint={"center_y": .5})); c.add_widget(tx)
            c.add_widget(MDIcon(icon="chevron-right", pos_hint={"center_y": .5}, size_hint_x=None, width=dp(24)))
            c.bind(on_release=lambda x, t=t, tg=tg: APP.go(tg[0], t, tg[1])); b.add_widget(c)
        sv.add_widget(b); self.add_widget(sv)

REPORTS = [("chart-box", "Rapport financier", "Entrées, sorties et solde de la caisse", ("report", "financier")),
           ("cash-plus", "Rapport des cotisations", "Détails des cotisations", ("report", "cotisations")),
           ("cash-minus", "Rapport des dépenses", "Détails des dépenses", ("report", "depenses")),
           ("calendar-check", "Rapport des activités", "Participation des membres", ("report", "activites")),
           ("account-group", "Rapport des membres", "Statistiques des membres", ("report", "membres")),
           ("calendar-star", "Rapport des événements", "Événements réalisés et à venir", ("report", "evenements"))]
ADMIN = [("account-cog", "Utilisateurs", "Créer, modifier, bloquer des utilisateurs", ("users", None)),
         ("shape", "Types d'activités", "Gérer les types d'activités", ("types_activite", None)),
         ("tag", "Motifs de cotisation", "Gérer les motifs et montants", ("motifs_cotisation", None)),
         ("tag-outline", "Motifs de dépenses", "Gérer les motifs et montants", ("motifs_depense", None)),
         ("cog", "Paramètres généraux", "Configuration de l'application", ("settings", None)),
         ("backup-restore", "Sauvegarde et restauration", "Sécuriser vos données", ("backup", None))]
RT = {r[3][1]: r[1] for r in REPORTS}

# ================================================================= rapports
def report_data(kind, d1, d2):
    A = (d1, d2); sec = []
    if kind == "financier":
        rows = []
        for d in DEV3:
            a = (d, d1, d2); cot = s("SELECT SUM(montant) FROM contributions WHERE devise=? AND date BETWEEN ? AND ?", a)
            of, di, ag = [s(f"SELECT SUM({c}) FROM activites WHERE devise=? AND date BETWEEN ? AND ?", a) for c in ("offrande", "dime", "action_grace")]
            dep = s("SELECT SUM(montant) FROM depenses WHERE devise=? AND date BETWEEN ? AND ?", a); ent = cot + of + di + ag
            rows.append((d, fmt(cot), fmt(of), fmt(di), fmt(ag), fmt(ent), fmt(dep), fmt(ent - dep)))
        sec += [("Entrées et sorties de la caisse", ["Devise", "Cotisations", "Offrandes", "Dîmes", "Actions de grâce", "Total entrées", "Dépenses", "Solde"], rows),
                ("Caisse disponible (cumul à ce jour)", ["Devise", "Disponible"], [(d, fmt(caisse(d))) for d in DEV3])]
    elif kind == "cotisations":
        sec += [("Total par motif", ["Motif", "Devise", "Total", "Versements"], [(r["m"], r["d"], fmt(r["t"]), r["n"]) for r in q(
                    "SELECT IFNULL(mo.nom,'?') m,c.devise d,SUM(c.montant) t,COUNT(*) n FROM contributions c LEFT JOIN motifs_cotisation mo ON mo.id=c.motif_id WHERE c.date BETWEEN ? AND ? GROUP BY m,d", A)]),
                ("Détail par membre", ["Membre", "Motif", "Total"], [(r["nm"], r["m"], f"{fmt(r['t'])} {r['d']}") for r in q(
                    """SELECT IFNULL(m.nom||' '||m.postnom,'?') nm,IFNULL(mo.nom,'?') m,c.devise d,SUM(c.montant) t FROM contributions c
                       LEFT JOIN members m ON m.id=c.member_id LEFT JOIN motifs_cotisation mo ON mo.id=c.motif_id
                       WHERE c.date BETWEEN ? AND ? GROUP BY c.member_id,c.motif_id,c.devise ORDER BY t DESC""", A)])]
    elif kind == "depenses":
        sec += [("Total par motif", ["Motif", "Devise", "Total", "Nombre"], [(r["motif"], r["devise"], fmt(r["t"]), r["n"]) for r in q(
                    "SELECT motif,devise,SUM(montant) t,COUNT(*) n FROM depenses WHERE date BETWEEN ? AND ? GROUP BY motif,devise", A)]),
                ("Liste des dépenses", ["Date", "Motif", "Montant"], [(r["date"], r["motif"], f"{fmt(r['montant'])} {r['devise']}") for r in q(
                    "SELECT * FROM depenses WHERE date BETWEEN ? AND ? ORDER BY date", A)])]
    elif kind == "activites":
        acts = [(jdate(r["date"]), r["type"], r["theme"] or "", r["participants"]) for r in q(
            "SELECT date,type,theme,participants FROM activites WHERE date BETWEEN ? AND ? ORDER BY date", A)]
        pw = per_words(d1, d2)[0]
        wk = (date.fromisoformat(d2) - date.fromisoformat(d1)).days <= 35; f_ = "%Y-S%W" if wk else "%Y-%m"
        sec += [(f"Activités réalisées durant {pw}", ["Dates", "Activités", "Thèmes", "Participants"], acts,
                 f"Nous nous sommes réunis {len(acts)} fois durant {pw}, avec le programme ci-dessous :"),
                ("Participation par type d'activité", ["Activité", "Séances", "Participants", "Moyenne", "Visiteurs"], [(r["type"], r["n"], r["p"], f"{r['p'] / r['n']:.0f}", r["v"]) for r in q(
                    "SELECT type,COUNT(*) n,IFNULL(SUM(participants),0) p,IFNULL(SUM(visiteurs),0) v FROM activites WHERE date BETWEEN ? AND ? GROUP BY type", A)]),
                (f"Participation par {'semaine' if wk else 'mois'}", ["Période", "Séances", "Participants"], [(r["per"], r["n"], r["p"]) for r in q(
                    f"SELECT strftime('{f_}',date) per,COUNT(*) n,IFNULL(SUM(participants),0) p FROM activites WHERE date BETWEEN ? AND ? GROUP BY per ORDER BY per", A)]),
                ("Membres ayant officié / prêché", ["Membre", "Officiant", "Prédicateur"], [(r["nm"], r["o"], r["p"]) for r in q(
                    """SELECT m.nom||' '||m.postnom nm,SUM(a.officiant_id=m.id) o,SUM(a.predicateur_id=m.id) p FROM members m
                       JOIN activites a ON a.officiant_id=m.id OR a.predicateur_id=m.id WHERE a.date BETWEEN ? AND ? GROUP BY m.id""", A)])]
    elif kind == "membres":
        n = lambda w="1=1", a=(): s(f"SELECT COUNT(*) FROM members WHERE {w}", a)
        sec += [("Effectif", ["Indicateur", "Valeur"], [("Total des membres", n()), ("Hommes", n("sexe='M'")), ("Femmes", n("sexe='F'")), ("Nouveaux sur la période", n("created BETWEEN ? AND ?", A))]),
                ("Répartition par commune", ["Commune", "Membres"], [(r[0] or "-", r[1]) for r in q("SELECT commune,COUNT(*) FROM members GROUP BY commune ORDER BY 2 DESC")])]
    else:
        t = date.today().isoformat()
        ev = lambda c: [(r["date"], r["titre"], r["lieu"], r["statut"]) for r in q(f"SELECT * FROM evenements WHERE date BETWEEN ? AND ? AND date{c}? ORDER BY date", (*A, t))]
        h = ["Date", "Événement", "Lieu", "Statut"]; sec += [("Événements réalisés", h, ev("<")), ("Événements à venir", h, ev(">="))]
    return sec

class ReportScreen(MDScreen):
    kind = "financier"; lock = False
    def __init__(self, **kw):
        super().__init__(**kw); self.md_bg_color = BG; self.data = []
        r = MDBoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8)); self.add_widget(r)
        q1 = MDBoxLayout(size_hint_y=None, height=dp(44), spacing=dp(6))
        for t, k in (("SEMAINE", "w"), ("MOIS", "m"), ("ANNÉE", "y")): q1.add_widget(MDRaisedButton(text=t, md_bg_color=PRIM, on_release=lambda x, k=k: self.period(k)))
        q1.add_widget(MDIconButton(icon="printer", on_release=self.imprimer)); r.add_widget(q1)
        q2 = MDBoxLayout(size_hint_y=None, height=dp(64), spacing=dp(6))
        self.f1 = ro_field("Du", "", pick_date); self.f2 = ro_field("Au", "", pick_date)
        for f in (self.f1, self.f2): f.bind(text=self.refresh); q2.add_widget(f)
        r.add_widget(q2)
        self.t = {k: MDTextField(hint_text=l, mode="rectangle", multiline=True) for k, l in
                  (("divers", "Divers / observations (imprimé)"), ("nb", "N.B (imprimé)"), ("verset", "Verset (imprimé)"))}
        sv = MDScrollView(); self.box = MDBoxLayout(orientation="vertical", spacing=dp(10), adaptive_height=True, padding=(0, 0, 0, dp(16)))
        sv.add_widget(self.box); r.add_widget(sv)

    def set_kind(self, k):
        self.kind = k or "financier"
        for w in self.t.values(): w.text = ""
        self.period("m")

    def period(self, k):
        t = date.today()
        if k == "w": a = t - timedelta(t.weekday()); b = a + timedelta(6)
        elif k == "m": a, b = map(date.fromisoformat, month_range(0))
        else: a, b = date(t.year, 1, 1), date(t.year, 12, 31)
        self.lock = True; self.f1.text, self.f2.text = a.isoformat(), b.isoformat(); self.lock = False; self.refresh()

    def refresh(self, *a):
        if self.lock or not (self.f1.text and self.f2.text): return
        self.data = report_data(self.kind, self.f1.text, self.f2.text); self.box.clear_widgets()
        self.box.add_widget(header_card())
        self.box.add_widget(MDLabel(text=f"{RT[self.kind]} {per_words(self.f1.text, self.f2.text)[1]}", font_style="Subtitle1", halign="center", adaptive_height=True))
        for i, (title, h, rows, *x) in enumerate(self.data, 1):
            c = card(); c.add_widget(MDLabel(text=f"{i}. {title}", font_style="Subtitle1", theme_text_color="Custom", text_color=PRIM, adaptive_height=True))
            if x and x[0]: c.add_widget(MDLabel(text=x[0], font_style="Caption", theme_text_color="Secondary", adaptive_height=True))
            if not rows: c.add_widget(MDLabel(text="Aucune donnée sur la période", theme_text_color="Secondary", adaptive_height=True))
            for r in rows:
                c.add_widget(MDLabel(text=f"[b]{r[0]}[/b]   " + "   ".join(f"{u}: {v}" for u, v in zip(h[1:], r[1:])), markup=True, adaptive_height=True))
            self.box.add_widget(c)
        for w in self.t.values(): self.box.add_widget(w)

    def imprimer(self, *a):
        print_report(self.kind, self.f1.text, self.f2.text, self.data, *(self.t[k].text.strip() for k in ("divers", "nb", "verset")))

# ================================================================= graphiques + tableau de bord
class Chart(Widget):
    def __init__(self, kind="line", **kw):
        super().__init__(size_hint_y=None, height=dp(210), **kw); self.kind, self.labels, self.series = kind, [], []
        self.bind(pos=self.draw, size=self.draw)

    def set(self, labels, series): self.labels, self.series = labels, series; self.draw()

    def _t(self, s_, x, y, al="c"):
        cl = CoreLabel(text=s_, font_size=dp(10)); cl.refresh(); t = cl.texture
        x -= t.width / 2 if al == "c" else t.width if al == "r" else 0
        Color(*TXT2); Rectangle(texture=t, pos=(x, y), size=t.size)

    def draw(self, *a):
        self.canvas.clear()
        if not self.labels or not self.series: return
        L, B, R, T = self.x + dp(44), self.y + dp(26), self.right - dp(8), self.top - dp(8)
        vals = [v for _, sr in self.series for v in sr]; mx, mn = max(vals + [0]), min(vals + [0]); rg = (mx - mn) or 1
        Y = lambda v: B + (v - mn) / rg * (T - B); n = len(self.labels); st = (R - L) / n
        with self.canvas:
            for k in range(5):
                y = B + (T - B) * k / 4; Color(*LINE); Line(points=[L, y, R, y], width=1); self._t(short(mn + rg * k / 4), L - dp(4), y - dp(5), "r")
            for i, lb in enumerate(self.labels): self._t(lb[:9], L + st * (i + .5), self.y + dp(6))
            for j, (col, sr) in enumerate(self.series):
                Color(*col)
                if self.kind == "line":
                    pts = [(L + st * (i + .5), Y(v)) for i, v in enumerate(sr)]
                    Line(points=[c for p in pts for c in p], width=dp(1.7))
                    for x, y in pts: Ellipse(pos=(x - dp(3), y - dp(3)), size=(dp(6), dp(6)))
                else:
                    bw = st * .7 / len(self.series)
                    for i, v in enumerate(sr): Rectangle(pos=(L + st * i + st * .15 + bw * j, min(Y(0), Y(v))), size=(bw - dp(2), abs(Y(v) - Y(0))))

T1 = [("home", "Tableau de bord", "dash"), ("account-group", "Membres", "members"), ("calendar-star", "Activités", "activites"),
      ("cash-multiple", "Cotisations", "contributions"), ("wallet", "Dépenses", "depenses")]
T2 = [("calendar-month", "Événements", "evenements"), ("bullhorn", "Communiqué", "communiques"), ("chart-bar", "Rapports", "rapports"),
      ("cog", "Administration", "admin"), ("calendar-clock", "Programme", "programme")]

def kpi(title, val, tr=None, ic=None, col=PRIM):
    c = card(); c.spacing = dp(6)
    if ic: c.add_widget(badge(MDIcon(icon=ic, halign="center", valign="middle", theme_text_color="Custom", text_color=col), tint(col), 12, 36))
    c.add_widget(T(val, "Subtitle1")); c.add_widget(T(title, "Caption", TXT2))
    if tr: c.add_widget(pill(tr, RED if tr.startswith("-") else GREEN))
    return c

def flows(dev):
    rows = [(r[0] or "", r[1] or 0) for r in q("SELECT date,SUM(montant) FROM contributions WHERE devise=? GROUP BY date", (dev,))]
    rows += [(r[0] or "", r[1] or 0) for r in q("SELECT date,SUM(offrande+dime+action_grace) FROM activites WHERE devise=? GROUP BY date", (dev,))]
    rows += [(r[0] or "", -(r[1] or 0)) for r in q("SELECT date,SUM(montant) FROM depenses WHERE devise=? GROUP BY date", (dev,))]
    return rows

def cum(fl, upto): return sum(v for d, v in fl if d <= upto)

class Hero(MDBoxLayout):
    def __init__(self, **kw):
        super().__init__(**kw)
        with self.canvas.before:
            Color(1, 1, 1, .07); self.e1 = Ellipse(); Color(1, 1, 1, .05); self.e2 = Ellipse()
        self.bind(pos=self.upd, size=self.upd)

    def upd(self, *a):
        h = self.height; d1, d2 = h * .8, h * .42
        self.e1.size = (d1, d1); self.e1.pos = (self.right - d1 - dp(8), self.top - d1 - dp(6))
        self.e2.size = (d2, d2); self.e2.pos = (self.right - d1 - d2 * .4, self.y + dp(8))

class DashScreen(MDScreen):
    cdev = None; cper = "Ce mois"; hide = False; ver = -1; day = None
    def __init__(self, **kw):
        super().__init__(**kw); self.md_bg_color = BG
        sv = MDScrollView(); self.box = MDBoxLayout(orientation="vertical", padding=(dp(14), dp(10), dp(14), dp(16)), spacing=dp(12), adaptive_height=True); sv.add_widget(self.box); self.add_widget(sv)

    def on_pre_enter(self, *a):
        if self.ver != VER[0] or self.day != date.today(): self.build()

    def cycle(self, w, opts, attr):
        pick_choice(w, [(x, x) for x in opts], lambda v: (setattr(self, attr, v), self.build()))

    def chart_pts(self):
        t = date.today(); fl = flows(self.cdev)
        if self.cper == "Ce mois":
            st, en = map(date.fromisoformat, month_range(0)); days = [x for x in (st + timedelta(7 * i) for i in range(5)) if x <= t]
            if t not in days: days.append(t)
            return [(f"{x.day} {MOIS[x.month - 1][:3]}", cum(fl, x.isoformat())) for x in days]
        rng = [month_range(o) for o in (range(-5, 1) if self.cper == "6 derniers mois" else range(1 - t.month, 1))]
        return [(MOIS[int(a[5:7]) - 1], cum(fl, e)) for a, e in rng]

    def build(self):
        b = self.box; b.clear_widgets(); t = date.today(); st, en = month_range(0); ps, pe = month_range(-1); self.ver = VER[0]; self.day = t; self.cdev = self.cdev if self.cdev in DEV3 else (cfg("devise") if cfg("devise") in DEV3 else "FC")
        g = MDBoxLayout(adaptive_height=True, spacing=dp(10)); lp = logo_path()
        if lp: g.add_widget(Image(source=lp, size_hint=(None, None), size=(dp(40), dp(40)), pos_hint={"center_y": .5}))
        L = MDBoxLayout(orientation="vertical", adaptive_height=True, pos_hint={"center_y": .5})
        L.add_widget(T(f"Bonjour, {(APP.user or '').capitalize()}", "H6")); L.add_widget(T(fr_date(t), "Caption", TXT2)); g.add_widget(L); b.add_widget(g)
        main = cfg("devise") if cfg("devise") in DEV3 else "FC"
        h = Hero(orientation="vertical", padding=dp(18), spacing=dp(6), adaptive_height=True, md_bg_color=PRIM, radius=[dp(20)])
        top = MDBoxLayout(adaptive_height=True); top.add_widget(T("Caisse disponible", "Caption", (1, 1, 1, .85)))
        top.add_widget(MDIconButton(icon="eye-off" if self.hide else "eye", theme_icon_color="Custom", icon_color=WHITE, on_release=lambda x: (setattr(self, "hide", not self.hide), self.build())))
        top.add_widget(MDFlatButton(text="DÉTAILS", theme_text_color="Custom", text_color=WHITE, on_release=lambda x: APP.go("report", kind="financier"))); h.add_widget(top)
        h.add_widget(T(f"•••• {main}" if self.hide else f"{fmt(caisse(main))} {main}", "H4", WHITE))
        pr = MDBoxLayout(adaptive_height=True, spacing=dp(8), padding=(0, dp(6), 0, 0))
        for d in DEV3:
            if d == main: continue
            p = MDBoxLayout(adaptive_size=True, padding=(dp(10), dp(4)), radius=[dp(12)], md_bg_color=(1, 1, 1, .16))
            p.add_widget(T(f"{d}   " + ("••••" if self.hide else fmt(caisse(d))), "Caption", WHITE, fit=True)); pr.add_widget(p)
        h.add_widget(pr); b.add_widget(h)
        b.add_widget(T("APERÇU DU MOIS", "Caption", TXT2))
        agg = {x[0]: x for x in q("SELECT devise,SUM(offrande),SUM(dime),SUM(action_grace) FROM activites WHERE date BETWEEN ? AND ? GROUP BY devise", (st, en))}
        row = MDGridLayout(cols=3, spacing=dp(10), adaptive_height=True)
        for i, (t_, ic, cl) in enumerate((("Offrandes", "gift-outline", AMBER), ("Dîmes", "cash", ACC), ("Action de grâce", "heart-outline", RED)), 1):
            row.add_widget(kpi(t_, "\n".join(f"{fmt(agg[d][i])} {d}" for d in DEV3 if d in agg and agg[d][i]) or "0 FC", None, ic, cl))
        b.add_widget(row)
        cot = {x[0]: x[1] for x in q("SELECT devise,SUM(montant) FROM contributions WHERE date BETWEEN ? AND ? GROUP BY devise", (st, en))}
        dep = {x[0]: x[1] for x in q("SELECT devise,SUM(montant) FROM depenses WHERE date BETWEEN ? AND ? GROUP BY devise", (st, en))}
        row = MDGridLayout(cols=2, spacing=dp(10), adaptive_height=True)
        for t_, dct, ic, cl in (("Cotisations du mois", cot, "cash-plus", GREEN), ("Dépenses du mois", dep, "cash-minus", RED)):
            row.add_widget(kpi(t_, "\n".join(f"{fmt(dct[d])} {d}" for d in DEV3 if dct.get(d)) or "0 FC", None, ic, cl))
        b.add_widget(row)
        tr = lambda cu, pr: None if not pr else f"{(cu - pr) * 100 / pr:+.0f} %"
        vis = lambda a, e: s("SELECT SUM(visiteurs) FROM activites WHERE date BETWEEN ? AND ?", (a, e))
        mem = lambda a, e: s("SELECT COUNT(*) FROM members WHERE created BETWEEN ? AND ?", (a, e))
        row = MDGridLayout(cols=2, spacing=dp(10), adaptive_height=True)
        row.add_widget(kpi("Visiteurs (mois)", str(vis(st, en)), tr(vis(st, en), vis(ps, pe)), "account-multiple-plus", ACC))
        row.add_widget(kpi("Nouveaux membres", str(mem(st, en)), tr(mem(st, en), mem(ps, pe)), "account-plus", PRIM)); b.add_widget(row)
        ev = q("SELECT * FROM evenements WHERE date>=? AND statut='Ouvert' ORDER BY date LIMIT 3", (t.isoformat(),))
        if ev:
            c = card(); c.spacing = dp(8); hd = MDBoxLayout(adaptive_height=True); hd.add_widget(T("Prochains événements", "Subtitle1"))
            hd.add_widget(MDFlatButton(text="VOIR TOUT", theme_text_color="Custom", text_color=PRIM, on_release=lambda x: APP.go("evenements"))); c.add_widget(hd)
            for e in ev:
                d = date.fromisoformat(e["date"]); rw = MDBoxLayout(adaptive_height=True, spacing=dp(10))
                rw.add_widget(badge(lab(f"{MOIS[d.month - 1][:3].upper()}\n{d.day}", ACC), tint(ACC), 12, pos_hint={"center_y": .5}))
                col = MDBoxLayout(orientation="vertical", adaptive_height=True, pos_hint={"center_y": .5})
                col.add_widget(T(e["titre"], "Subtitle2")); col.add_widget(T(f"{e['debut']} • {e['lieu']}", "Caption", TXT2)); rw.add_widget(col); c.add_widget(rw)
            b.add_widget(c)
        c = card(); c.spacing = dp(8); hd = MDBoxLayout(adaptive_height=True, spacing=dp(6))
        hd.add_widget(T(f"Évolution de la caisse ({self.cdev})", "Subtitle1"))
        for txt, opts, attr in ((self.cdev, DEV3, "cdev"), (self.cper, ["Ce mois", "6 derniers mois", "Cette année"], "cper")):
            bt = MDRaisedButton(text=txt + " ▾", md_bg_color=tint(PRIM, .14), theme_text_color="Custom", text_color=PRIM, elevation=0)
            bt.bind(on_release=lambda w, o=opts, a=attr: self.cycle(w, o, a)); hd.add_widget(bt)
        c.add_widget(hd); ch = Chart("line"); pts = self.chart_pts(); ch.set([p[0] for p in pts], [(PRIM, [p[1] for p in pts])]); c.add_widget(ch); b.add_widget(c)
        c = card(); c.spacing = dp(8); c.add_widget(T("Participation aux réunions", "Subtitle1"))
        c.add_widget(MDLabel(text=f"[color={hexc(PRIM)}]Mois en cours[/color]    [color={hexc(ACC)}]Mois passé[/color]", markup=True, font_style="Caption", adaptive_height=True))
        types = [x[0] for x in q("SELECT nom FROM types_activite ORDER BY nom")]
        pr = {x[0]: (x[1] or 0, x[2] or 0) for x in q(
            "SELECT type,SUM(CASE WHEN date BETWEEN ? AND ? THEN participants ELSE 0 END),SUM(CASE WHEN date BETWEEN ? AND ? THEN participants ELSE 0 END) FROM activites GROUP BY type",
            (st, en, ps, pe))}
        ch = Chart("bar"); ch.set(types, [(PRIM, [pr.get(x, (0, 0))[0] for x in types]), (ACC, [pr.get(x, (0, 0))[1] for x in types])]); c.add_widget(ch); b.add_widget(c)

# ================================================================= paramètres & sauvegarde
class SettingsScreen(MDScreen):
    FIELDS = (("nom", "Nom de l'Église / communauté"), ("slogan", "Slogan"), ("devise", "Devise principale (FC ou USD)"),
              ("entete1", "En-tête des rapports : ligne 1"), ("entete2", "En-tête des rapports : ligne 2"),
              ("depart", "Département / service"), ("ville", "Ville (Fait à …)"), ("signataire", "Signataire (Pour le comité : …)"))
    def __init__(self, **kw):
        super().__init__(**kw); self.md_bg_color = BG
        b = MDBoxLayout(orientation="vertical", padding=dp(16), spacing=dp(12), adaptive_height=True)
        b.add_widget(T("THÈME", "Caption", TXT2)); sw = MDBoxLayout(adaptive_height=True, spacing=dp(12)); cur_t = cfg("theme") or "Ciel"
        for nm, th in THEMES.items():
            on = nm == cur_t
            it = TapBox(orientation="vertical", adaptive_height=True, spacing=dp(4), on_release=lambda x, nm=nm: APP.set_theme(nm))
            dot = MDBoxLayout(size_hint=(None, None), size=(dp(48), dp(48)), radius=[dp(24)], md_bg_color=th["PRIM"], pos_hint={"center_x": .5})
            if on: dot.add_widget(MDIcon(icon="check", halign="center", valign="middle", theme_text_color="Custom", text_color=WHITE))
            it.add_widget(dot); it.add_widget(T(nm, "Caption", TXT if on else TXT2, halign="center")); sw.add_widget(it)
        b.add_widget(sw)
        lg = MDBoxLayout(adaptive_height=True, spacing=dp(10)); self.prev = Image(size_hint=(None, None), size=(dp(80), dp(80))); lg.add_widget(self.prev)
        col = MDBoxLayout(orientation="vertical", adaptive_height=True, spacing=dp(6), pos_hint={"center_y": .5})
        col.add_widget(MDLabel(text="Logo (connexion, tableau de bord et rapports)", font_style="Caption", adaptive_height=True))
        col.add_widget(MDRectangleFlatIconButton(text="CHOISIR LE LOGO", icon="image", on_release=self.pick_logo))
        col.add_widget(MDFlatButton(text="RETIRER LE LOGO", on_release=self.rm_logo)); lg.add_widget(col); b.add_widget(lg)
        self.f = {k: MDTextField(hint_text=l, mode="rectangle") for k, l in self.FIELDS}
        for w in self.f.values(): b.add_widget(w)
        b.add_widget(MDRaisedButton(text="ENREGISTRER", md_bg_color=PRIM, on_release=self.save))
        sv = MDScrollView(); sv.add_widget(b); self.add_widget(sv)

    def on_pre_enter(self, *a):
        for k, w in self.f.items(): w.text = cfg(k)
        self.show()

    def show(self):
        self.prev.source = logo_path() or ""; self.prev.reload()

    def pick_logo(self, *a):
        from plyer import filechooser
        filechooser.open_file(filters=[["Images", "*.png", "*.jpg", "*.jpeg"]], on_selection=lambda sel: sel and Clock.schedule_once(lambda dt: self._logo(sel[0]), 0))

    def _logo(self, path):
        try:
            dst = os.path.join(APP.user_data_dir, "logo_" + datetime.now().strftime("%H%M%S") + os.path.splitext(path)[1].lower())
            shutil.copy(path, dst); old = logo_path()
            if old and old != dst: os.remove(old)
            setcfg("logo", dst); self.show(); APP.brand(); toast("Logo enregistré")
        except Exception as e: toast("Logo impossible : " + str(e))

    def rm_logo(self, *a):
        old = logo_path()
        if old: os.remove(old)
        setcfg("logo", ""); self.show(); APP.brand()

    def save(self, *a):
        if self.f["devise"].text.strip().upper() not in DEV3: return toast("Devise invalide")
        for k, w in self.f.items(): setcfg(k, w.text.strip().upper() if k == "devise" else w.text.strip())
        APP.brand(); toast("Paramètres enregistrés")

class BackupScreen(MDScreen):
    def __init__(self, **kw):
        super().__init__(**kw); self.md_bg_color = BG
        b = MDBoxLayout(orientation="vertical", padding=dp(16), spacing=dp(14), adaptive_height=True, pos_hint={"top": 1})
        b.add_widget(MDLabel(text="Sauvegardez régulièrement vos données. Une restauration remplace toutes les données actuelles.", theme_text_color="Secondary", adaptive_height=True))
        b.add_widget(MDFillRoundFlatIconButton(text="SAUVEGARDER MAINTENANT", icon="content-save", md_bg_color=PRIM, on_release=self.backup))
        b.add_widget(MDRectangleFlatIconButton(text="RESTAURER UNE SAUVEGARDE", icon="backup-restore", on_release=self.restore)); self.add_widget(b)

    def backup(self, *a):
        DB.commit(); p = os.path.join(outdir("GestionCommunaute"), f"sauvegarde_{datetime.now():%Y%m%d_%H%M%S}.db")
        shutil.copy(APP.dbpath, p); toast("Sauvegarde créée : " + p)

    def restore(self, *a):
        from plyer import filechooser
        filechooser.open_file(filters=[["Sauvegarde", "*.db"]], on_selection=lambda sel: sel and Clock.schedule_once(lambda dt: self._restore(sel[0]), 0))

    def _restore(self, path):
        try: c = sqlite3.connect(path); c.execute("SELECT 1 FROM users LIMIT 1"); c.close()
        except Exception: return toast("Fichier de sauvegarde invalide")
        DB.close(); shutil.copy(path, APP.dbpath); init_db(APP.dbpath); VER[0] += 1; toast("Données restaurées"); APP.logout()

# ================================================================= application
KV = """
ScreenManager:
    MDScreen:
        id: loginscr
        name: "login"
        md_bg_color: app.NAVY
        MDBoxLayout:
            orientation: "vertical"
            padding: dp(20)
            spacing: dp(10)
            Image:
                id: plogo
                size_hint_y: None
                height: 0
                opacity: 0
            MDIcon:
                id: picon
                icon: "dove"
                halign: "center"
                font_size: "72sp"
                theme_text_color: "Custom"
                text_color: 1, 1, 1, 1
                size_hint_y: None
                height: dp(100)
            MDLabel:
                id: ptitle
                text: "Ma Communauté"
                halign: "center"
                font_style: "H4"
                theme_text_color: "Custom"
                text_color: 1, 1, 1, 1
                adaptive_height: True
            MDLabel:
                id: ptag
                text: "Foi · Unité · Service"
                halign: "center"
                theme_text_color: "Custom"
                text_color: .8, .88, 1, 1
                adaptive_height: True
            Widget:
            MDCard:
                id: logincard
                orientation: "vertical"
                adaptive_height: True
                padding: dp(18)
                spacing: dp(8)
                radius: [dp(24)]
                md_bg_color: 1, 1, 1, 1
                MDTextField:
                    id: user
                    hint_text: "Nom d'utilisateur"
                    icon_left: "account-outline"
                    mode: "rectangle"
                MDRelativeLayout:
                    size_hint_y: None
                    height: dp(64)
                    MDTextField:
                        id: pwd
                        hint_text: "Mot de passe"
                        icon_left: "lock-outline"
                        password: True
                        mode: "rectangle"
                        on_text_validate: app.login(user.text, pwd.text)
                    MDIconButton:
                        icon: "eye-off"
                        pos_hint: {"center_y": .5}
                        pos: pwd.width - self.width + dp(8), 0
                        on_release:
                            self.icon = "eye" if self.icon == "eye-off" else "eye-off"
                            pwd.password = not pwd.password
                MDBoxLayout:
                    adaptive_height: True
                    MDCheckbox:
                        id: remember
                        size_hint: None, None
                        size: dp(36), dp(36)
                    MDLabel:
                        text: "Se souvenir de moi"
                        font_style: "Caption"
                        adaptive_height: True
                        pos_hint: {"center_y": .5}
                MDFillRoundFlatButton:
                    id: loginbtn
                    text: "SE CONNECTER"
                    size_hint_x: 1
                    md_bg_color: app.PRIM
                    on_release: app.login(user.text, pwd.text)
                MDFlatButton:
                    text: "MOT DE PASSE OUBLIÉ ?"
                    pos_hint: {"center_x": .5}
                    on_release: app.forgot()
                MDLabel:
                    id: msg
                    text: ""
                    halign: "center"
                    font_style: "Caption"
                    theme_text_color: "Custom"
                    text_color: .85, .2, .25, 1
                    adaptive_height: True
                MDLabel:
                    text: "Après 5 tentatives échouées, votre compte sera bloqué."
                    halign: "center"
                    font_style: "Caption"
                    theme_text_color: "Secondary"
                    adaptive_height: True
            MDLabel:
                text: "Ensemble pour une communauté forte"
                halign: "center"
                font_style: "Caption"
                theme_text_color: "Custom"
                text_color: .8, .88, 1, 1
                size_hint_y: None
                height: dp(28)
    MDScreen:
        name: "main"
        MDBoxLayout:
            orientation: "vertical"
            MDTopAppBar:
                id: bar
                title: "Ma Communauté"
                md_bg_color: app.PRIM
                left_action_items: []
                right_action_items: [["bell-outline", lambda x: app.notifs()], ["account-circle", lambda x: app.profile()]]
            MDBoxLayout:
                id: topnav
                size_hint_y: None
                height: dp(58)
                md_bg_color: app.PRIM
            MDScreenManager:
                id: content
            MDBoxLayout:
                id: botnav
                size_hint_y: None
                height: dp(62)
                md_bg_color: 1, 1, 1, 1
"""

TITLES = {"members": "Membres", "activites": "Activités", "contributions": "Cotisations / Contributions", "depenses": "Dépenses", "evenements": "Événements",
          "communiques": "Communiqués", "programme": "Programme", "rapports": "Rapports", "admin": "Administration", "users": "Utilisateurs",
          "types_activite": "Types d'activités", "motifs_cotisation": "Motifs de cotisation", "motifs_depense": "Motifs de dépenses",
          "settings": "Paramètres généraux", "backup": "Sauvegarde et restauration"}
BACK = {k: "admin" for k in ("users", "types_activite", "motifs_cotisation", "motifs_depense", "settings", "backup")}; BACK["report"] = "rapports"

NAVW = {}

def make_nav(bar, items, dark=False):
    bar.clear_widgets()
    for ic, lb, n in items:
        if n == "admin" and APP.role != "admin": continue
        it = TapBox(orientation="vertical", padding=(0, dp(6), 0, dp(4)), spacing=dp(2), on_release=lambda x, n=n: APP.go(n))
        pill_ = MDBoxLayout(size_hint=(None, None), size=(dp(56), dp(30)), radius=[dp(15)], md_bg_color=(0, 0, 0, 0), pos_hint={"center_x": .5})
        icon = MDIcon(icon=ic, halign="center", valign="middle", theme_text_color="Custom", text_color=GREY); pill_.add_widget(icon); it.add_widget(pill_)
        label = MDLabel(text="Accueil" if n == "dash" else "Admin" if n == "admin" else lb, font_style="Caption", halign="center",
                        theme_text_color="Custom", text_color=GREY, adaptive_height=True)
        it.add_widget(label); bar.add_widget(it); NAVW.setdefault(n, []).append((pill_, icon, label, dark))

def set_nav(active):
    for n, lst in NAVW.items():
        for pill_, icon, label, dark in lst:
            on = n == active
            if dark:
                pill_.md_bg_color = (1, 1, 1, .22) if on else (0, 0, 0, 0); icon.text_color = label.text_color = WHITE if on else (1, 1, 1, .72)
            else:
                pill_.md_bg_color = tint(PRIM, .14) if on else (0, 0, 0, 0); icon.text_color = label.text_color = PRIM if on else GREY

class ErpApp(MDApp):
    NAVY, PRIM = NAVY, PRIM
    user = role = uid = None; cur = "dash"

    def build(self):
        global APP
        APP = self; self.title = "Ma Communauté"
        self.theme_cls.theme_style = "Light"; self.theme_cls.primary_palette = "Purple"; self.theme_cls.primary_hue = "700"
        self.dbpath = os.path.join(self.user_data_dir, "erp.db"); init_db(self.dbpath); apply_theme(cfg("theme"))
        self.ui = sm = Builder.load_string(KV); sm.size_hint = (None, None)
        shell = MDFloatLayout()
        with shell.canvas.before:
            Color(.12, .12, .15, 1); frame = RoundedRectangle(radius=[dp(18)])
        shell.add_widget(sm)
        def fit(*a):
            W, H = Window.width, Window.height; framed = W > dp(470)
            w = min(dp(430), W); h = min(H - (dp(20) if framed else 0), dp(900))
            sm.size = (w, h); sm.pos = ((W - w) / 2, (H - h) / 2)
            frame.size = (w + dp(16), h + dp(16)) if framed else (0, 0); frame.pos = (sm.x - dp(8), sm.y - dp(8))
        Window.bind(size=fit); fit()
        return shell

    def on_start(self):
        if platform == "android":
            try:
                from android.permissions import request_permissions, Permission
                request_permissions([Permission.WRITE_EXTERNAL_STORAGE, Permission.READ_EXTERNAL_STORAGE])
            except Exception: pass
        c = self.ui.ids.content; c.transition = NoTransition(); self.ui.transition = NoTransition()
        self.make_screens(); self.recolor()
        if not kivymd.__version__.startswith("1.2"): Clock.schedule_once(lambda dt: toast(f"KivyMD {kivymd.__version__} détecté : la version 1.2.0 est requise"), 1)
        self.brand(); ids = self.ui.ids; ids.user.text = cfg("remember") or ""; ids.remember.active = bool(cfg("remember"))

    def make_screens(self):
        c = self.ui.ids.content
        for sc in list(c.screens): c.remove_widget(sc)
        for sc in (DashScreen(name="dash"), ListScreen(["members"], name="members"), ListScreen(["activites"], name="activites"),
                   ListScreen(["contributions"], name="contributions"), ListScreen(["depenses"], name="depenses"),
                   ListScreen(["evenements"], name="evenements"), ListScreen(["communiques"], name="communiques"),
                   ListScreen(["programme", "programme_mois"], name="programme"), MenuScreen(REPORTS, name="rapports"), ReportScreen(name="report"),
                   MenuScreen(ADMIN, name="admin"), ListScreen(["users"], name="users"), ListScreen(["types_activite"], name="types_activite"),
                   ListScreen(["motifs_cotisation"], name="motifs_cotisation"), ListScreen(["motifs_depense"], name="motifs_depense"),
                   SettingsScreen(name="settings"), BackupScreen(name="backup")): c.add_widget(sc)

    def recolor(self):
        ids = self.ui.ids
        ids.bar.md_bg_color = PRIM; ids.topnav.md_bg_color = PRIM; ids.botnav.md_bg_color = CARD
        ids.loginscr.md_bg_color = NAVY; ids.logincard.md_bg_color = CARD; ids.loginbtn.md_bg_color = PRIM
        Window.clearcolor = tuple(c * .93 for c in BG[:3]) + (1,)

    def set_theme(self, name):
        setcfg("theme", name); apply_theme(name); VER[0] += 1; ids = self.ui.ids; cur = self.cur
        self.recolor(); self.make_screens(); NAVW.clear(); make_nav(ids.topnav, T1, True); make_nav(ids.botnav, T2)
        self.go(cur); toast(f"Thème « {name} » appliqué")

    def brand(self):
        ids = self.ui.ids; ids.ptitle.text = cfg("nom"); ids.ptag.text = cfg("slogan"); lp = logo_path()
        ids.plogo.source = lp or ""; ids.plogo.height = dp(100) if lp else 0; ids.plogo.opacity = 1 if lp else 0
        ids.picon.height = 0 if lp else dp(100); ids.picon.opacity = 0 if lp else 1
        if lp: ids.plogo.reload()
        if self.cur == "dash": ids.bar.title = cfg("nom")

    # --- navigation
    def go(self, n, t=None, kind=None):
        ids = self.ui.ids
        if n == "report": ids.content.get_screen("report").set_kind(kind); t = t or RT[kind or "financier"]
        ids.content.current = n; self.cur = n; ids.bar.title = cfg("nom") if n == "dash" else (t or TITLES.get(n, ""))
        want = [] if n == "dash" else [["arrow-left", lambda x: self.go(BACK.get(self.cur, "dash"))]]
        if bool(want) != bool(ids.bar.left_action_items): ids.bar.left_action_items = want
        a = n
        while a in BACK: a = BACK[a]
        set_nav(a)

    def notifs(self):
        t = date.today(); ev = q("SELECT titre,date FROM evenements WHERE date BETWEEN ? AND ? AND statut='Ouvert' ORDER BY date", (t.isoformat(), (t + timedelta(7)).isoformat()))
        co = q("SELECT titre FROM communiques WHERE statut='Publié' ORDER BY date DESC LIMIT 3")
        txt = "\n".join(["Événements (7 jours) :"] + [f"• {r['titre']} — {fr_short(r['date'])}" for r in ev] if ev else []) + \
              ("\n\n" if ev and co else "") + "\n".join(["Derniers communiqués :"] + [f"• {r['titre']}" for r in co] if co else [])
        MDDialog(title="Notifications", text=txt or "Aucune notification").open()

    def profile(self):
        dlg = MDDialog(title=(self.user or "").capitalize(), text=f"Rôle : {self.role}", buttons=[
            MDFlatButton(text="MOT DE PASSE", on_release=lambda x: (dlg.dismiss(), self.new_password(self.uid, False))),
            MDRaisedButton(text="DÉCONNEXION", md_bg_color=RED, on_release=lambda x: (dlg.dismiss(), self.logout()))]); dlg.open()

    # --- connexion
    def forgot(self):
        MDDialog(title="Mot de passe oublié ?", text="Demandez à un administrateur de réinitialiser votre mot de passe (Administration > Utilisateurs > Modifier).").open()

    def login(self, u, p):
        ids = self.ui.ids; r = q("SELECT * FROM users WHERE username=?", (u.strip(),), one=True)
        if not r: ids.msg.text = "Identifiants incorrects"; return
        if r["blocked"]: ids.msg.text = "Compte bloqué. Contactez l'administrateur."; return
        if r["password_hash"] != hp(p):
            n = r["attempts"] + 1; bl = int(n >= 5); q("UPDATE users SET attempts=?,blocked=? WHERE id=?", (n, bl, r["id"]), commit=True)
            ids.msg.text = "Compte bloqué après 5 tentatives" if bl else f"Mot de passe incorrect ({5 - n} essai(s) restant(s))"; return
        q("UPDATE users SET attempts=0 WHERE id=?", (r["id"],), commit=True)
        self.user, self.role, self.uid = r["username"], r["role"], r["id"]; setcfg("remember", r["username"] if ids.remember.active else "")
        self.new_password(r["id"]) if r["must_change"] else self.enter()

    def new_password(self, uid, forced=True):
        a = MDTextField(hint_text="Nouveau mot de passe (6 car. min.)", password=True, mode="rectangle")
        b = MDTextField(hint_text="Confirmer le mot de passe", password=True, mode="rectangle")
        box = MDBoxLayout(orientation="vertical", spacing=dp(12), size_hint_y=None, height=dp(150), padding=(0, dp(8), 0, 0)); box.add_widget(a); box.add_widget(b)
        def ok(x):
            if len(a.text) < 6 or a.text != b.text or a.text == "admin123": return toast("Mot de passe invalide ou différent")
            q("UPDATE users SET password_hash=?,must_change=0 WHERE id=?", (hp(a.text), uid), commit=True); dlg.dismiss()
            self.enter() if forced else toast("Mot de passe modifié")
        btn = [MDRaisedButton(text="VALIDER", md_bg_color=PRIM, on_release=ok)]
        if not forced: btn.insert(0, MDFlatButton(text="ANNULER", on_release=lambda x: dlg.dismiss()))
        dlg = MDDialog(title="Changez votre mot de passe" if forced else "Nouveau mot de passe", type="custom", content_cls=box, auto_dismiss=not forced, buttons=btn); dlg.open()

    def enter(self):
        ids = self.ui.ids; ids.pwd.text = ids.msg.text = ""; NAVW.clear(); make_nav(ids.topnav, T1, True); make_nav(ids.botnav, T2); self.ui.current = "main"
        d = ids.content.get_screen("dash"); d.ver = -1; self.go("dash"); d.on_pre_enter()

    def logout(self): self.user = self.role = self.uid = None; self.cur = "dash"; self.ui.current = "login"

if __name__ == "__main__":
    ErpApp().run()
