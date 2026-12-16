#!/usr/bin/env python3
"""Builds index.html (Norwegian) and en.html (English) from one template.
Run from the repo root:  python3 tools/build.py"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS = open(os.path.join(ROOT, 'tools', 'base.css')).read()

EXTRA_CSS = r"""
/* events */
.events{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.events .head{text-align:center}
.events .head .sec-sub{margin-left:auto;margin-right:auto}
.evlist{display:grid;gap:28px;max-width:860px;margin:0 auto}
.evcard{background:var(--bg);border:1px solid var(--line);border-radius:4px;padding:34px 36px}
.evcard .when{text-transform:uppercase;letter-spacing:.22em;font-size:.72rem;color:var(--gold);font-family:Jost,sans-serif;font-weight:500}
.evcard h3{font-size:2rem;margin:10px 0 12px}
.evcard .where{color:var(--muted);font-size:.95rem}
.evcard .where a{text-decoration:none;border-bottom:1px solid var(--line)}
.evcard .desc{margin-top:18px;color:#454c47;font-weight:300;white-space:pre-line}
.evcard .tiers{list-style:none;margin-top:22px;border-top:1px solid var(--line)}
.evcard .tiers li{display:flex;justify-content:space-between;gap:16px;padding:12px 0;border-bottom:1px solid var(--line)}
.evcard .tiers small{display:block;color:var(--muted);font-size:.85rem;font-weight:300}
.evcard .tiers b{font-family:Jost,sans-serif;font-weight:500;font-size:1.1rem;white-space:nowrap}
.evcard .foot{display:flex;flex-wrap:wrap;gap:14px 22px;align-items:center;justify-content:space-between;margin-top:24px}
.evcard .left{color:var(--berry);font-size:.92rem}
.evcard .cta{margin-top:0}
.evcard.sold .cta{background:#9aa09a;pointer-events:none}
.evempty{text-align:center;color:var(--muted);max-width:52ch;margin:0 auto}
.skel{height:220px;border-radius:4px;background:linear-gradient(90deg,#efe9dc 0,#f7f2e7 50%,#efe9dc 100%);background-size:200% 100%;animation:sk 1.4s infinite}
@keyframes sk{to{background-position:-200% 0}}

/* booking form: tickets */
.evbox{padding:12px 14px;border:1px solid #d8cfba;border-radius:2px;background:#fff}
.tk{border:1px solid #d8cfba;border-radius:2px;background:#fff}
.tk .t{display:grid;grid-template-columns:1fr auto;gap:12px;align-items:center;padding:14px;border-bottom:1px solid var(--line)}
.tk .t:last-child{border-bottom:0}
.tk .nm{font-weight:600;font-size:.98rem;line-height:1.3}
.tk .nt{display:block;color:var(--muted);font-size:.82rem;font-weight:400;line-height:1.4;margin-top:2px}
.tk .pr{display:block;color:var(--green);font-size:.88rem;margin-top:3px}
.step{display:flex;align-items:center;gap:4px}
.step button{width:40px;height:40px;border:1px solid #d8cfba;background:var(--bg);border-radius:50%;font:500 1.2rem Jost,sans-serif;color:var(--green);cursor:pointer;line-height:1}
.step button:disabled{opacity:.35;cursor:default}
.step output{min-width:2ch;text-align:center;font:500 1.15rem Jost,sans-serif}
.total{display:flex;justify-content:space-between;align-items:baseline;margin-top:14px;padding:12px 2px 0;border-top:1px solid #d8cfba}
.total span{font-size:.85rem;color:var(--muted)}
.total b{font:500 1.5rem Jost,sans-serif;color:var(--green)}
.agenote{font-size:.8rem;color:var(--muted);margin-top:8px}
.lang{font-size:.72rem;letter-spacing:.16em;text-transform:uppercase;text-decoration:none;color:var(--muted);margin-right:20px;font-family:Jost,sans-serif}
.navr{display:flex;align-items:center}
@media(max-width:900px){.evcard{padding:26px 22px}.evcard h3{font-size:1.7rem}.evcard .cta{width:100%}}
"""

S = {
 'nb': dict(
   lang='nb', file='index.html', other='en.html', otherLabel='English',
   title='Nordic Hub | Mat, arrangementer og catering i Alfaz del Pi',
   desc='Nordic Hub i Alfaz del Pi, Alicante. Nordisk mat med ferske, lokale råvarer, temakvelder, arrangementer og catering. Se kommende arrangementer og bestill plass.',
   navBook='Arrangementer',
   eyebrow='Alfaz del Pi &middot; Alicante',
   h1='Nordisk mat, <em>gode</em> folk',
   lead='Temakvelder, felles bord og nordiske smaker laget med ferske, lokale råvarer. Se hva som skjer, og sikre deg plass.',
   cta='Se kommende arrangementer',
   heroAlt='Anrettet rett hos Nordic Hub',
   evKicker='Kalender', evTitle='Kommende arrangementer',
   evSub='Plassene er begrenset. Velg et arrangement og bestill direkte her.',
   whoKicker='Hvem er vi', whoTitle='To kjøkken, ett bord',
   whoSub='Hodene bak Nordic Private Chef og Backyard Burger har slått seg sammen for å skape noe nytt: en fusjon av smaker, kreativitet og uforglemmelige matopplevelser.',
   karloRole='Kokk', karloText='Bak Nordic Hub og Nordic Private Chef, med over 20 års erfaring fra kjøkkenet.',
   naderRole='Eventansvarlig', naderText='Gründer og driver av Backyard Burger.',
   tag='Ditt arrangement. Dine folk. Vårt sted.',
   occ='Bursdager, familiesammenkomster, firmaarrangementer, temakvelder og gourmetkvelder. Kontakt oss, så skreddersyr vi kvelden.',
   bookKicker='Reserver plassen din', bookTitle='Bestill plass',
   bookSub='Velg arrangement og antall billetter. Vi bekrefter på e-post.',
   steps=['Velg arrangement og antall billetter.', 'Vi bekrefter bestillingen på e-post.', 'Du betaler med den sikre betalingslenken for å låse plassene.'],
   paynote='Vi sender deg en betalingslenke på e-post. Betalingen skjer på forhånd og er det som reserverer plassen din.',
   contact='Foretrekker du å snakke med oss? Ring eller send melding på <a href="tel:+46704022116">+46 70 402 21 16</a> eller <a href="https://wa.me/46704022116" target="_blank" rel="noopener">WhatsApp</a>.',
   lName='Fullt navn', lEmail='E-post', lPhone='Telefon', lNotes='Kostholdsbehov eller kommentarer',
   phNotes='Vegetar, allergier, ønsker om plassering...',
   submit='Send bestilling', sending='Sender...',
   fine='Når du sender skjemaet godtar du at vi bruker opplysningene dine kun til å behandle bestillingen.',
   thanks='Takk!',
   done='Vi har mottatt forespørselen din og sender deg en betalingslenke på e-post. Betalingen skjer på forhånd og reserverer plassen din.',
   invalid='Fyll inn navn, en gyldig e-postadresse og telefonnummer.',
   err='Noe gikk galt. Prøv igjen, eller kontakt oss på +46 70 402 21 16.',
   sticky='Kommende arrangementer', stickyBtn='Bestill plass',
 ),
 'en': dict(
   lang='en', file='en.html', other='index.html', otherLabel='Norsk',
   title='Nordic Hub | Food, events and catering in Alfaz del Pi',
   desc='Nordic Hub in Alfaz del Pi, Alicante. Nordic food made with fresh local ingredients, themed evenings, events and catering. See upcoming events and book your seats.',
   navBook='Events',
   eyebrow='Alfaz del Pi &middot; Alicante',
   h1='Nordic food, <em>good</em> people',
   lead='Themed evenings, shared tables and Nordic flavours made with fresh local ingredients. See what is on and save your seats.',
   cta='See upcoming events',
   heroAlt='Plated dish at Nordic Hub',
   evKicker='Calendar', evTitle='Upcoming events',
   evSub='Seats are limited. Choose an event and book right here.',
   whoKicker='Who we are', whoTitle='Two kitchens, one table',
   whoSub='The people behind Nordic Private Chef and Backyard Burger have joined forces to create something new: a fusion of flavours, creativity and memorable food experiences.',
   karloRole='Chef', karloText='Behind Nordic Hub and Nordic Private Chef, with more than 20 years in the kitchen.',
   naderRole='Events', naderText='Founder and owner of Backyard Burger.',
   tag='Your event. Your people. Our place.',
   occ='Birthdays, family gatherings, company events, themed nights and gourmet evenings. Get in touch and we will tailor the evening.',
   bookKicker='Save your seat', bookTitle='Book your seats',
   bookSub='Choose the event and the number of tickets. We confirm by email.',
   steps=['Choose the event and the number of tickets.', 'We confirm your booking by email.', 'You pay with the secure payment link to lock in your seats.'],
   paynote='We will email you a payment link. Payment is made in advance and is what reserves your seat.',
   contact='Prefer to talk to us? Call or message <a href="tel:+46704022116">+46 70 402 21 16</a> or <a href="https://wa.me/46704022116" target="_blank" rel="noopener">WhatsApp</a>.',
   lName='Full name', lEmail='Email', lPhone='Phone', lNotes='Dietary needs or comments',
   phNotes='Vegetarian, allergies, seating wishes...',
   submit='Send booking', sending='Sending...',
   fine='By sending the form you agree that we use your details only to handle the booking.',
   thanks='Thank you!',
   done='We have your request and will email you a payment link. Payment is made in advance and reserves your seat.',
   invalid='Please fill in your name, a valid email and your phone number.',
   err='Something went wrong. Please try again or contact us on +46 70 402 21 16.',
   sticky='Upcoming events', stickyBtn='Book now',
 ),
}

T = r"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#f7f4ed">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/img/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" hreflang="nb" href="https://nordichub.es/">
<link rel="alternate" hreflang="en" href="https://nordichub.es/en.html">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500;600&family=Open+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>

<header class="hero">
  <div class="wrap">
    <nav class="nav">
      <a class="logo" href="/{selfhref}" aria-label="Nordic Hub"><img src="/img/logo-dark.png" alt="Nordic Hub - Food · Events · Catering" width="1200" height="287"></a>
      <span class="navr"><a class="lang" href="/{otherhref}">{otherLabel}</a><a class="btn-s" href="#events">{navBook}</a></span>
    </nav>
    <div class="herogrid">
      <div>
        <p class="eyebrow">{eyebrow}</p>
        <h1>{h1}</h1>
        <p class="lead">{lead}</p>
        <a class="cta" href="#events">{cta}</a>
      </div>
      <div class="heroimg"><img src="/img/food.jpg" alt="{heroAlt}" width="900" height="1350"></div>
    </div>
  </div>
</header>

<section class="events" id="events">
  <div class="wrap">
    <div class="head">
      <p class="kicker">{evKicker}</p>
      <h2 class="sec-title">{evTitle}</h2>
      <p class="sec-sub">{evSub}</p>
    </div>
    <div class="evlist" id="evlist"><div class="skel"></div></div>
  </div>
</section>

<section class="who">
  <div class="wrap">
    <div class="head">
    <p class="kicker">{whoKicker}</p>
    <h2 class="sec-title">{whoTitle}</h2>
    <p class="sec-sub">{whoSub}</p>
    </div>
    <div class="chefs">
      <div class="chef k">
        <img src="/img/karlo.jpg" alt="Karlo" loading="lazy" width="1000" height="667">
        <div class="t"><span class="role">{karloRole}</span><h3>Karlo</h3><p>{karloText}</p>
          <a class="lnk" href="https://www.instagram.com/nordicprivatechef/" target="_blank" rel="noopener">@nordicprivatechef</a></div>
      </div>
      <div class="chef n">
        <img src="/img/nader.jpg" alt="Nader" loading="lazy" width="700" height="1050">
        <div class="t"><span class="role">{naderRole}</span><h3>Nader</h3><p>{naderText}</p>
          <a class="lnk" href="https://backyardburger.app" target="_blank" rel="noopener">backyardburger.app</a></div>
      </div>
    </div>
    <p class="tag2">{tag}</p>
    <p class="occ">{occ}</p>
  </div>
</section>

<section class="book" id="book">
  <div class="wrap bookgrid">
    <div>
      <p class="kicker">{bookKicker}</p>
      <h2 class="sec-title">{bookTitle}</h2>
      <p class="sec-sub">{bookSub}</p>
      <ol class="steps">{steps}</ol>
      <p class="paynote">{paynote}</p>
      <p class="contact">{contact}</p>
    </div>

    <div>
      <form id="f" novalidate>
        <div id="fields">
          <div id="evpick"></div>
          <div id="tickets"></div>
          <div class="row">
            <div><label for="name">{lName}<span class="req" aria-hidden="true">*</span></label><input id="name" name="name" required autocomplete="name"></div>
            <div><label for="email">{lEmail}<span class="req" aria-hidden="true">*</span></label><input id="email" name="email" type="email" required autocomplete="email"></div>
          </div>
          <label for="phone">{lPhone}<span class="req" aria-hidden="true">*</span></label><input id="phone" name="phone" type="tel" autocomplete="tel" required>
          <label for="notes">{lNotes}</label>
          <textarea id="notes" name="notes" placeholder="{phNotes}"></textarea>
          <input class="hp" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
          <button class="submit" id="btn" type="submit">{submit}</button>
          <p class="err" id="err" role="alert"></p>
          <p class="fine">{fine}</p>
        </div>
        <div class="done" id="done" role="status">
          <h3>{thanks}</h3>
          <p id="donemsg">{done}</p>
        </div>
      </form>
    </div>
  </div>
</section>

<footer>
  <div class="wrap">
    <a class="logo" href="/{selfhref}" aria-label="Nordic Hub"><img src="/img/logo-dark.png" alt="Nordic Hub - Food · Events · Catering" width="1200" height="287"></a><br>
    <a href="https://www.google.com/maps/search/?api=1&amp;query=C.+Manises+18+03580+Alfaz+del+Pi+Alicante" target="_blank" rel="noopener">C. Manises, 18, Plaza de Sol, 03580 Alfaz del Pi, Alicante</a><br>
    <a href="tel:+46704022116">+46 70 402 21 16</a> &middot; <a href="mailto:info@nordichub.es">info@nordichub.es</a>
  </div>
</footer>

<div class="sticky" id="sticky"><div>{sticky}</div><a href="#events">{stickyBtn}</a></div>

<script src="/config.js"></script>
<script src="/events.js"></script>
<script>
(function(){
  var f=document.getElementById("f"), btn=document.getElementById("btn"), err=document.getElementById("err");
  function fail(m){err.textContent=m;err.style.display="block"}
  f.addEventListener("submit",function(e){
    e.preventDefault(); err.style.display="none";
    var d=Object.fromEntries(new FormData(f).entries());
    if(d._gotcha) return;
    if(!d.name||!/^\S+@\S+\.\S+$/.test(d.email||"")||!(d.phone||"").trim()){fail({invalid!r});return}
    btn.disabled=true; btn.textContent={sending!r};
    NH.submit(d).then(function(res){
      if(res.ok){document.getElementById("fields").style.display="none";document.getElementById("done").style.display="block";}
      else fail(res.msg);
    }).catch(function(){fail({err!r})}).then(function(){btn.disabled=false;btn.textContent={submit!r};});
  });

  document.documentElement.classList.add("js");
  var sel=".sec-title,.kicker,.sec-sub,.chef,.tag2,.occ,.steps,.contact,form";
  var els=[].slice.call(document.querySelectorAll(sel));
  els.forEach(function(el){el.classList.add("reveal")});
  if("IntersectionObserver" in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.12,rootMargin:"0px 0px -6% 0px"});
    els.forEach(function(el){io.observe(el)});
  } else els.forEach(function(el){el.classList.add("in")});
  var bar=document.getElementById("sticky"), hero=document.querySelector(".hero"), ev=document.getElementById("events"), book=document.getElementById("book");
  function vis(el){var r=el.getBoundingClientRect();return r.top<window.innerHeight*.8&&r.bottom>0}
  function upd(){bar.classList.toggle("show",hero.getBoundingClientRect().bottom<80&&!vis(ev)&&!vis(book))}
  window.addEventListener("scroll",upd,{passive:true}); window.addEventListener("resize",upd); upd();
})();
</script>
</body>
</html>
"""

def js(s):
    import json
    return json.dumps(s, ensure_ascii=False)

for k, v in S.items():
    d = dict(v)
    d['css'] = CSS + EXTRA_CSS
    d['steps'] = ''.join('<li>%s</li>' % x for x in v['steps'])
    d['selfhref'] = '' if k == 'nb' else 'en.html'
    d['otherhref'] = 'en.html' if k == 'nb' else ''
    html = T
    # JS string literals
    for key in ('invalid', 'sending', 'err', 'submit'):
        html = html.replace('{%s!r}' % key, js(v[key]))
    # protect literal braces inside the script/css by formatting only known keys
    for key, val in d.items():
        html = html.replace('{%s}' % key, str(val))
    open(os.path.join(ROOT, v['file']), 'w').write(html)
    print('wrote', v['file'], len(html))
