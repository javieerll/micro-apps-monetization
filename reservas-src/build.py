#!/usr/bin/env python3
"""Genera las apps de reservas desde una sola plantilla: barbería (/) y salón de mujer (/salon/), cada una con app de cliente y panel /negocio/."""
import os, json, shutil
SRC=open('src/app.html').read(); SW=open('src/sw.js').read()
BARBER_HERO='''<svg class="pole" viewBox="0 0 200 300" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
    <defs><pattern id="st" width="60" height="60" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="60" height="60" fill="#fff"/><rect width="20" height="60" fill="#1f4fa8"/><rect x="30" width="20" height="60" fill="#7a0c1f"/></pattern>
    <linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset=".45" stop-color="#fff" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></linearGradient></defs>
    <rect x="70" y="0" width="90" height="300" fill="url(#st)"/><rect x="70" y="0" width="90" height="300" fill="url(#sh)"/>
  </svg>'''
SALON_HERO='''<svg class="pole" viewBox="0 0 300 300" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">
    <g fill="none" stroke-linecap="round">
      <path d="M40 -10 C 120 60, 20 140, 110 210 S 160 320, 240 330" stroke="#e9c58f" stroke-width="2.2" opacity=".9"/>
      <path d="M70 -10 C 150 60, 50 140, 140 210 S 190 320, 270 330" stroke="#fff" stroke-width="1.4" opacity=".55"/>
      <path d="M100 -10 C 180 60, 80 140, 170 210 S 220 320, 300 330" stroke="#e9c58f" stroke-width="3.2" opacity=".75"/>
      <path d="M130 -10 C 210 60, 110 140, 200 210 S 250 320, 330 330" stroke="#fff" stroke-width="1" opacity=".45"/>
      <path d="M160 -10 C 240 60, 140 140, 230 210 S 280 320, 360 330" stroke="#e9c58f" stroke-width="1.6" opacity=".6"/>
      <path d="M190 -10 C 270 60, 170 140, 260 210 S 310 320, 390 330" stroke="#fff" stroke-width="2.4" opacity=".35"/>
    </g>
  </svg>'''
V={
 'barberia':dict(
   DIR='', APP='barberia', DEMO='demo-barberia', DEFCOLOR='#b3122e', THEME='#b3122e',
   FONTS='https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800&family=Inter:wght@400;500;600&display=swap',
   BRIEF='''/* VOICE: seguro y artesanal, como un buen barbero; frases cortas.
   IDEA: el libro de citas de la barbería, con la cabecera como un poste de barbero.
   PICTURE: la propia reserva (servicio → día → hora) bajo una banda a rayas con el nombre del local.
   COLOUR and TYPE: color de marca de cada negocio, azul poste, tinta casi negra; Big Shoulders + Inter.
   LAYOUT: una columna de pasos para el cliente; panel del negocio en dos columnas que se apilan en móvil. */''',
   ROOTVARS='--bg:light-dark(#fbfaf8,#121317);--card:light-dark(#fff,#1b1d23);--ink:light-dark(#16181d,#eeeef0);--mute:light-dark(#5d6270,#a3a8b4);--line:light-dark(#e4e2de,#2c2f37);--brand:#b3122e;--pole:#1f4fa8;--hf:"Big Shoulders Display",Impact,sans-serif;--hw:800',
   HERO=BARBER_HERO, EXTRACSS='', NAVNAME='Reservas', T_SVC='Elige servicio', LARGO='', CLIENTES='tus clientes',
   FICHA_LBL='Ficha del cliente: corte habitual, número de máquina, preferencias', FICHA_PH='Ej.: degradado bajo, máquina del 1 a los lados, tijera arriba. Barba perfilada.',
   CATS='["Corte","Barba","Color","Otros"]', TIPOS='["Barbería","Peluquería","Peluquería y barbería"]', LOGOCHAR='✂',
   cli=dict(TITLE='Pide tu cita', DESC='Reserva tu cita en la barbería o peluquería: elige servicio, profesional, día y hora libre.', APPTITLE='Citas', H1='Cargando…', TITLEPRE='Pide tu cita · '),
   neg=dict(TITLE='Mi negocio · Agenda', DESC='Panel del negocio: agenda de citas en directo, avisos de nuevas reservas y ajustes.', APPTITLE='Mi negocio', H1='Panel del negocio', TITLEPRE='Pide tu cita · '),
   man_cli=dict(name='Pide tu cita',short_name='Citas',description='Reserva tu cita en la barbería o peluquería.',background_color='#fbfaf8',theme_color='#b3122e'),
   man_neg=dict(name='Mi negocio · Agenda de citas',short_name='Mi negocio',description='Agenda de citas de tu barbería o peluquería, con avisos de nuevas reservas.',background_color='#16181d',theme_color='#16181d'),
   icons='icons/barberia'),
 'salon':dict(
   DIR='salon', APP='salon', DEMO='demo-salon', DEFCOLOR='#7a2f5e', THEME='#7a2f5e',
   FONTS='https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Inter:wght@400;500;600&display=swap',
   BRIEF='''/* VOICE: cercana y cuidada, como la peluquera de confianza; frases cortas, sin cursiladas.
   IDEA: la agenda del salón, con mechones dorados que caen por la cabecera.
   PICTURE: la reserva (servicios → día → hora) bajo una cabecera ciruela con trazos de pelo en oro.
   COLOUR and TYPE: color de marca de cada salón (por defecto ciruela), oro suave, fondo crema rosado; Cormorant Garamond + Inter.
   LAYOUT: una columna de pasos para la clienta; panel del salón en dos columnas que se apilan en móvil. */''',
   ROOTVARS='--bg:light-dark(#fbf6f3,#161115);--card:light-dark(#fff,#211a1f);--ink:light-dark(#2b1f27,#f3ecf0);--mute:light-dark(#6f5f69,#b6a7b0);--line:light-dark(#eddfe1,#382c33);--brand:#7a2f5e;--pole:#8a5a1f;--hf:"Cormorant Garamond",Georgia,serif;--hw:700',
   HERO=SALON_HERO,
   EXTRACSS='''.hero{background:radial-gradient(120% 140% at 0% 0%,color-mix(in srgb,var(--brand) 70%,#fff 0%) 0%,var(--brand) 45%,color-mix(in srgb,var(--brand) 70%,#000) 100%)}
.hero svg.pole{width:min(55%,460px);right:0;opacity:1}
.hero h1{font-size:clamp(38px,6.5vw,58px);letter-spacing:.005em}
.logo{font-style:italic;color:var(--brand);border:2px solid #e9c58f}
.step{border-radius:20px}.step h2{font-size:30px}
.btn,.chip,.slot{border-radius:999px}
.ticket{border:1.5px solid #c9a46a;background:linear-gradient(180deg,color-mix(in srgb,#e9c58f 14%,transparent),transparent 60%)}
.ticket h2{font-size:56px}
.day b{font-size:28px}
h1,h2,h3,.logo,.day b,.ag .t,.kpi b,nav strong{font-variant-numeric:lining-nums;font-feature-settings:'lnum' 1}
.tabs a[aria-current=page]{background:var(--brand)}
@media(max-width:600px){.hero svg.pole{opacity:.5}}''',
   NAVNAME='Citas', T_SVC='¿Qué te hacemos?',
   LARGO='<div class="lbl" style="margin-top:16px">Largo de tu pelo (opcional, orienta el precio «desde»)</div><div class="chips"><button type="button" class="chip" data-act="largo" data-v="Corto" aria-pressed="false">Corto</button><button type="button" class="chip" data-act="largo" data-v="Medio" aria-pressed="false">Medio</button><button type="button" class="chip" data-act="largo" data-v="Largo" aria-pressed="false">Largo</button><button type="button" class="chip" data-act="largo" data-v="Muy largo" aria-pressed="false">Muy largo</button></div>',
   CLIENTES='tus clientas',
   FICHA_LBL='Ficha de la clienta: fórmula de color, técnica, preferencias', FICHA_PH='Ej.: raíz 6.0 + 20 vol, 35 min. Matiz perla. Le gusta el flequillo cortina, no muy corto atrás.',
   CATS='["Corte","Color","Peinados","Tratamientos","Estética"]', TIPOS='["Peluquería de mujer","Salón de belleza","Peluquería","Centro de estética"]', LOGOCHAR='✿',
   cli=dict(TITLE='Pide tu cita', DESC='Reserva tu cita en tu peluquería: elige servicios, profesional, día y hora libre. Te avisamos antes en el móvil.', APPTITLE='Mi cita', H1='Cargando…', TITLEPRE='Pide tu cita · '),
   neg=dict(TITLE='Mi salón · Agenda', DESC='Panel del salón: agenda de citas en directo, fichas de clientas y avisos de nuevas reservas.', APPTITLE='Mi salón', H1='Panel del salón', TITLEPRE='Pide tu cita · '),
   man_cli=dict(name='Pide tu cita',short_name='Mi cita',description='Reserva tu cita en la peluquería y recibe el aviso en el móvil.',background_color='#fbf6f3',theme_color='#7a2f5e'),
   man_neg=dict(name='Mi salón · Agenda de citas',short_name='Mi salón',description='Agenda de citas de tu peluquería, fichas de clientas y avisos de nuevas reservas.',background_color='#2b1f27',theme_color='#2b1f27'),
   icons='icons/salon'),
}
OUT='build'
shutil.rmtree(OUT,ignore_errors=True)
for key,v in V.items():
    for mode in ('cliente','negocio'):
        d=os.path.join(OUT,v['DIR'],'negocio' if mode=='negocio' else '')
        os.makedirs(d,exist_ok=True)
        rep={k:val for k,val in v.items() if isinstance(val,str)}
        rep.update(v['cli' if mode=='cliente' else 'neg']); rep['MODE']=mode
        h=SRC
        for k,val in rep.items(): h=h.replace('{{'+k+'}}',val)
        assert '{{' not in h, (key,mode,h[h.index('{{'):h.index('{{')+40])
        open(os.path.join(d,'index.html'),'w').write(h)
        open(os.path.join(d,'sw.js'),'w').write(SW.replace('{{CACHE}}',f'{key}-{mode}-v3'))
        m=dict(v['man_cli' if mode=='cliente' else 'man_neg']); m.update(start_url='./',scope='./',display='standalone',lang='es',
          icons=[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icon-maskable.png","sizes":"512x512","type":"image/png","purpose":"maskable"}])
        m={k:m[k] for k in ['name','short_name','description','start_url','scope','display','background_color','theme_color','lang','icons']}
        open(os.path.join(d,'manifest.webmanifest'),'w').write(json.dumps(m,ensure_ascii=False,indent=2))
        src_icons=os.path.join(v['icons'],mode)
        for f in os.listdir(src_icons): shutil.copy(os.path.join(src_icons,f),d)
print('built')
