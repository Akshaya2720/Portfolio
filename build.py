from pathlib import Path
import json,os
os.chdir(Path(__file__).resolve().parent)
def write(path,s):Path(path).write_text(s)
def data(k,obj):
 path='data/'+k+'.json'
 if not Path(path).exists():write(path,json.dumps(obj,ensure_ascii=False,indent=2))
 return json.loads(Path(path).read_text())
P=data('projects',[dict(zip('name id category status repo color problem approach steps tools outcome next'.split(),l.split('|'))) for l in Path('projects.txt').read_text().splitlines()])
info=data('profile',dict(email='akshayar9702@gmail.com',github='https://github.com/Akshaya2720',linkedin='https://www.linkedin.com/in/akshaya-r-92a062298'))
email,gh,li=[info[k] for k in ['email','github','linkedin']]
social=f'<a href="{gh}">GitHub ↗</a><a href="{li}">LinkedIn ↗</a><a href="mailto:{email}">Email ↗</a>'
download='<a class="btn" href="@assets/resume/Akshaya-R.pdf" download>Download Resume <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5"/></svg></a>'
star='<svg class="star" viewBox="0 0 40 40" aria-hidden="true">'+''.join(f'<path d="M20 0v40" stroke="currentColor" stroke-width="5" transform="rotate({i*30} 20 20)"/>' for i in range(6))+'</svg>'
globe='<svg width="32" height="32" fill="none" stroke="currentColor" viewBox="0 0 32 32"><circle cx="16" cy="16" r="14"/><ellipse cx="16" cy="16" rx="7" ry="14"/><path d="M2 16h28M5 8Q16 12 27 8M5 24Q16 20 27 24"/></svg>'
write('favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 55 45"><text y="36" fill="#7654b4" font-family="Arial" font-size="42" font-weight="bold" letter-spacing="-6">AR</text></svg>')
def page(slug,title,body,cls=''):
 root='../' if '/' in slug else ''
 home=slug=='index'
 nav=''.join(f'<a href="{("#"+n.lower()) if home else "@"+n.lower()+".html"}">{n}</a>' for n in 'About Work Experience Achievements Contact'.split())
 schema={'@context':'https://schema.org','@type':'Person','name':'Akshaya R','sameAs':[li,gh]}
 if root:schema={'@context':'https://schema.org','@type':'CreativeWork','name':title,'author':schema}
 scripts=''.join('<script defer src="@js/'+s+'.js"></script>' for s in 'gsap.min ScrollTrigger.min main navigation animations projects gallery particles'.split())
 desc='Akshaya R’s portfolio of AI, medical imaging, computer vision and product experiments in Kerala, India.'
 html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · Akshaya R</title><meta name="description" content="{desc}"><meta property="og:title" content="{title} · Akshaya R"><meta property="og:description" content="{desc}"><meta property="og:image" content="@assets/images/avatar.webp"><link rel="icon" href="@favicon.svg"><link rel="stylesheet" href="@css/style.css"><script type="application/ld+json">{json.dumps(schema)}</script>{scripts}</head>
<body class="{cls} noj"><script>document.body.classList.remove("noj")</script><a class="skip" href="#main">Skip to content</a><div id="progress"></div>
<header><a class="logo" href="@index.html"><strong>AR</strong> Akshaya R</a><nav>{nav}</nav><a class="btn quick" href="@quick-profile.html">Quick Profile <span>↗</span></a></header>
<button id="menu" aria-label="Open menu">☰</button><dialog id="drawer"><button aria-label="Close menu">×</button><a href="@index.html">Home</a>{nav}<a href="@quick-profile.html">Quick Profile</a></dialog>
<main id="main">{body}</main><footer><div>© <time>2026</time> Akshaya R</div><div>Designed around curiosity. Built with intelligence.</div><a href="#main">Back to top ↑</a></footer></body></html>"""
 if not home and not root:html=html.replace('<h2>','<h1 class="mainhead">',1).replace('</h2>','</h1>',1)
 html=html.replace('↗' ,'<svg class="arrow" width="1em" height="1em" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M5 19 19 5M5 5h14v14"/></svg>').replace('☰','<svg width="21" height="18" stroke="currentColor" stroke-width="2"><path d="M0 5H21M0 13H21"/></svg>')
 write(slug+'.html',html.replace('@assets',root+'assets').replace('@js/',root+'js/').replace('@css/',root+'css/').replace('href="@','href="'+root))
hero=f"""<section id="hero">
<canvas id="waves" aria-hidden="true"></canvas>
<div class="marquee" aria-hidden="true">AKSHAYA R <span>— AKSHAYA R —</span></div>
<div class="orbit"></div><i class="orb one"></i><i class="orb two"></i><i class="orb three"></i><i class="twinkle">✦</i><i class="twinkle second">✦</i>
<img class="avatar" src="@assets/images/avatar.webp" srcset="@assets/images/small.webp 560w, @assets/images/avatar.webp 1140w" sizes="(max-width:700px) 80vw, 48vw" alt="Illustrated portrait of Akshaya R in a lavender hoodie" fetchpriority="high">
<div class="role">{star}<h1>AI &amp; Data Science<br>Research &amp; Innovation</h1>
<a class="btn primary" href="#work">Explore My Work <span>↗</span></a>{download}</div>
<div class="location">{globe}<div>Based in<br><b>Kerala, India</b></div></div>
<div class="networks">{social}</div><a class="down" href="#about"><span>↓</span> Scroll to explore</a></section>"""
def section(k,title,content,label=''):
 return f'<section class="block" id="{k}"><small>{star}{label or k}</small><h2>{title}</h2>{content}</section>'
def timeline(entries):
 return ''.join(f'<details><summary>{s}</summary><p>{t}</p></details>' for s,t in entries)
edu=timeline([('Mumbai · Early education','I studied in Mumbai through ninth standard before moving to Kerala.'),('Kerala · SSLC 85%','I completed my secondary education in Kerala.'),('VHSE · Junior Software Developer 95%','Vocational study introduced me to programming and web development.'),('2023–2027 · B.Tech · CGPA 8.47','Final year in Artificial Intelligence and Data Science at Sreepathy Institute of Management and Technology, Palakkad.'),('Research and development','My projects range from knee sound analysis to computer vision for parking.'),('Now · Medical imaging','I’m learning how PACS handles DICOM files from storage to display.')])
about=section('about','Curiosity drives everything I build.',f"""<div class="split"><button class="photo" aria-label="Enlarge portrait"><img loading="lazy" src="@assets/images/profile.webp" alt="Akshaya R"></button><div><p class="lead">I'm Akshaya R, a final-year Artificial Intelligence and Data Science student in Kerala. I build software and explore healthcare AI, research and entrepreneurship.</p><p>I start with a problem someone faces, ask what they need and research possible solutions. Then I build a prototype, test where the model falls short and use those results to improve the next version.</p>{edu}</div></div>""")
def visual(p):
 return f'<canvas class="scene" data-scene="{p["id"]}" style="background:#{p.get("color","eae2f8")}" width="900" height="480" aria-label="Illustration of {p["name"]}">{p["name"]}</canvas>'
def row(i):
 p=P[i];url='@projects/'+p['id']+'.html'
 return f"""<a class="row" data-type="{p['category']}" href="{url}"><sup>{i+1:02}</sup><div>{p['name']}<em>{p.get('tools',p['status'])}</em></div><span>{p['category']}</span><b>↗</b>{visual(p) if i<16 else ''}</a>"""
def filters(items):
 return '<div class="filters">'+''.join(f'<button aria-pressed="{str(k=="All").lower()}">{k}</button>' for k in ['All',*dict.fromkeys(items)])+'</div>'
work=section('work','Selected work.',''.join(row(i) for i in range(6))+'<a class="btn primary" href="@work.html">All Projects (22) ↗</a>','Featured projects')
archive=section('archive','All projects.',filters([p['category'] for p in P])+''.join(row(i) for i in range(len(P))))
archive+=section('repositories','More on GitHub.','<div class="more">'+''.join(f'<a href="{url}">{name} ↗</a>' for name,url in json.loads(Path('data/repositories.json').read_text()).items())+'</div>','Additional repositories')
def source(p):
 return f'<a class="btn primary" href="{gh}/{p["repo"]}">View on GitHub ↗</a>' if p['repo'] else ''
photos=[('detection.jpg','ParkXplore · YOLO vehicle detections'),('occupancy.jpg','ParkXplore · Occupancy overlay'),('digits.png','MNIST · Handwritten digit prediction')]
def gallery(items):
 return section('outputs','Project gallery.','<div class="masonry">'+''.join(f'<button class="photo"><img loading="lazy" src="@assets/images/{f}" alt="{caption}"><span>{caption}</span></button>' for f,caption in items)+'</div>','Repository images')
for i,p in enumerate(P):
 n=P[(i+1)%len(P)]
 body=f"""<article style="--tone:#{p.get('color','eae2f8')}"><div class="block"><a href="@work.html">← All projects</a><h1>{p['name']}</h1><small>{p['category']} / {p['status']}</small>{source(p)}</div>"""
 if i<16:
  body+=f"""<div class="study"><figure>{visual(p)}<figcaption>Illustrative simulation · {p['name']}</figcaption></figure><div>"""
  for k,l in zip('problem approach steps tools outcome next'.split(),['The problem','My approach','Workflow','Tools and methods','Project findings','Challenges and next steps']):
   body+=f'<h3>{l}</h3><p>{p[k]}</p>'
  body+='</div></div>'
 if p['id']=='parkxplore':body+=gallery(photos[:2])
 if p['id']=='mnist':body+=gallery(photos[2:])
 body+=f'<div class="block"><a class="lead" href="@projects/{n["id"]}.html">Next project · {n["name"]} ↗</a></div></article>'
 page('projects/'+p['id'],p['name'],body)
E=data('achievements',{'Achievements':['First prize · AI & Data Science paper presentation, 2026','SheBuilt Tech 3.0 · CUSAT · Top 10 and KSUM pre-incubation invitation','Complyra · Selected for incubation'],'Leadership':['PALS Community Lead · 2025–26','IEEE SB SIMAT · Content Lead 2025 and Tech Coordinator 2026'],'Hackathons':['NASA Space Apps · Thrissur','Agentic AI · KSUM Kochi','Digital University Kerala','HackNova','Cepheus','EcoInnovators','Tink-Her-Hack','Smart India Hackathon · Internal round','ODO · CUSAT','Meta Global AI','Layover · Kochi','Arm AI Developer Challenge'],'Workshops':['PALS Kerala Tinkathon','Srishti Innovate · Robotics'],'Conferences':['DevFest Thiruvananthapuram','AgentCon','TechVerse','IIT Palakkad AI Summit'],'Research':['AASHVAS · Knee acoustics','ParkXplore · Vehicle detection'],'Activities':['IEEE Student Branch','Kahani','Portfolio Vista']})
events=section('achievements','Milestones.',filters(E)+'<div class="rail">'+''.join(f'<div data-type="{k}"><small>{k} {" / Participation" if k in ["Hackathons","Conferences","Workshops"] else ""}</small><h3>{v}</h3></div>' for k in E for v in E[k])+'</div><button class="prev" aria-label="Previous event">←</button><button class="next" aria-label="Next event">→</button>')
experience=section('experience','Experience.',timeline([('2022 · Keltron Knowledge Services Group','Junior Software Developer on-the-job training. Built web applications using Python, Django, HTML, CSS and JavaScript.'),('2025 · Keltron Knowledge Center, Thrissur','AI internship. Built LitLoom with Python, NLP and a Tkinter desktop interface.'),('2025–26 · Leadership','PALS Community Lead and IEEE SB SIMAT Content Lead, then Tech Coordinator.'),('Training and industrial exposure','Five days of robotics training with Srishti Innovate and an industrial visit to Inker Robotics.'),('Hackathon product development','Developed prototypes for joint screening, subscription management and local travel.'),('Digital human research','Planned ER-NeRF integration and retrieval for organizational questions.'),('Startup incubation','Researching how institutions organize accreditation evidence with Complyra.'),('Current learning','Tracing DICOM files through Orthanc and OHIF in Mini PACS.')]))
skills={'Programming':'Python SQL JavaScript HTML CSS','Artificial intelligence':'Machine_Learning Deep_Learning NLP Computer_Vision Generative_AI Agentic_AI RAG','Libraries':'Scikit-learn TensorFlow PyTorch Pandas NumPy OpenCV Ultralytics_YOLO','Development':'Django FastAPI React Vite Next.js Flutter','Databases':'MySQL PostgreSQL','Healthcare · Learning':'PACS DICOM Orthanc OHIF pydicom','Tools':'Git GitHub VS_Code Docker Roboflow Hugging_Face OpenRouter ChatGPT Claude Gemini'}
skill=section('skills','The tools behind the ideas.','<div class="map">'+''.join('<div><svg class="branch" viewBox="0 0 22 80" preserveAspectRatio="none" aria-hidden="true"><path d="M8 0v80M8 40h14"/><circle cx="8" cy="40" r="4"/></svg><strong>'+k+'</strong>'+''.join('<button>'+t.replace('_',' ')+'</button>' for t in v.split())+'</div>' for k,v in skills.items())+'<output aria-live="polite">Select a skill to see related work.</output></div>')
start=section('ventures','From ideas to impact.','<div class="duo">'+''.join(f'<a href="@projects/{p["id"]}.html">{visual(p)}<h3>{p["name"]} ↗</h3><p>{p["problem"]}</p><small>{p["status"]}</small></a>' for p in [P[4],P[12]])+'</div>','Entrepreneurship')
research=section('research','Currently Exploring',timeline(data('notes',[['Healthcare AI and medical imaging','How can an AI result stay connected to the right study in a clinical PACS and DICOM workflow?'],['Generative AI and digital humans','I’m exploring how retrieval, speech and face rendering fit together in an avatar project.'],['Agentic AI','I’m studying the gap between interpreting a desktop command and completing it reliably.'],['Computer vision and AI product development','I’m exploring how camera perspective affects the parking information a driver sees.']])))
lab=section('lab','Intelligence Meets <i>Imagination.</i>','<p>Building intelligent systems, exploring emerging technologies and solving real-world problems through AI.</p><div class="modes">'+''.join(f'<button data-mode="{m}">{t}</button>' for m,t in zip(['net','aashvas','parkxplore','mini-pacs','er-nerf','martian-map','ar'],['Network','Acoustics','Detection','Imaging','Digital human','Mars','AR']))+'</div><canvas class="scene" data-scene="net" width="900" height="480"></canvas><label>Simulation speed <input type="range" min="0" max="3" step=".1" value="1"></label>','Visual lab · Illustrative simulations')
contact=section('contact',"Let's build something meaningful.",f"""<div class="split"><div><p class="lead">Open to AI and machine learning opportunities, research collaborations, internships and innovative product development.</p><a href="mailto:{email}">{email}</a><p class="links">{social}</p>{download}</div><form action="mailto:{email}" method="post" enctype="text/plain"><label>Name<input name="name" required></label><label>Email<input name="email" type="email" required></label><label>Message<textarea name="message" required></textarea></label><button class="btn primary">Open email app ↗</button></form></div>""")
profile=section('profile','Akshaya R',f'<p class="lead">Final-year AI & Data Science student building machine learning, computer vision and NLP applications in Kerala.</p>{download}<p class="links">{social}</p><p>{email}</p>'+''.join(f'<h3>{k}</h3><p>{v}</p>' for k,v in [('Education','SIMAT · B.Tech 2023–27 · CGPA 8.47 · VHSE 95% · SSLC 85%'),('Skills','Python, SQL, PyTorch, Scikit-learn, YOLO, Django, FastAPI, MySQL and Git. Learning PACS and DICOM.'),('Experience','Keltron AI internship (2025) and junior developer training (2022). IEEE SB SIMAT Tech Coordinator and PALS Community Lead.'),('Achievements','First prize in departmental paper presentation, SheBuilt Tech Top 10 and Complyra incubation selection.'),('Selected work',' · '.join(f'<a href="@projects/{p["id"]}.html">{p["name"]} ↗</a>' for p in P[:6]))]),'Quick profile')
page('index','AI & Data Science',hero+about+work+lab+skill+experience+events+start+research+gallery(photos)+contact,'home')
for s,b in [('work',archive),('about',about+skill+research),('experience',experience+start),('achievements',events),('contact',contact),('quick-profile',profile)]:page(s,s.replace('-',' ').title(),b,'plain' if s=='quick-profile' else '')
write('robots.txt','User-agent: *\nAllow: /')
write('sitemap.xml','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://akshaya2720.github.io/Portfolio/'+str(p)+'</loc></url>' for p in Path('.').rglob('*.html'))+'</urlset>')
