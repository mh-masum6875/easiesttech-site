"""Shared fragments and the first group of pages."""
from content import *

ILLUS = """<figure class="illus"><svg viewBox="0 0 480 340" role="img" aria-label="Illustration: a camera view with three tracked people, a dashed zone and a counting line. Not real footage.">
<rect class="il-bg" width="480" height="340"/>
<g class="il-grid"><path d="M0 70H480M0 120H480M0 190H480M0 270H480"/><path d="M240 0V340M120 0L40 340M360 0L440 340"/></g>
<polygon class="il-zone" points="40,215 440,215 462,320 18,320"/>
<text class="il-zt" x="34" y="240" aria-hidden="true">Zone A</text>
<line class="il-line" x1="30" y1="150" x2="450" y2="150"/>
<text class="il-zt" x="22" y="142" aria-hidden="true">Count line</text>
<g class="il-person"><circle cx="120" cy="150" r="13"/><rect x="104" y="166" width="32" height="76" rx="14"/><circle cx="250" cy="196" r="14"/><rect x="233" y="213" width="34" height="84" rx="15"/><circle cx="372" cy="104" r="11"/><rect x="359" y="118" width="26" height="62" rx="12"/></g>
<g><rect class="il-box" x="92" y="120" width="56" height="130"/><rect class="il-tag" x="92" y="98" width="48" height="22"/><text class="il-tagt" x="98" y="114" aria-hidden="true">ID 1</text>
<rect class="il-box" x="220" y="164" width="60" height="140"/><rect class="il-tag" x="220" y="142" width="48" height="22"/><text class="il-tagt" x="226" y="158" aria-hidden="true">ID 2</text>
<rect class="il-box" x="348" y="76" width="50" height="112"/><rect class="il-tag" x="348" y="54" width="48" height="22"/><text class="il-tagt" x="354" y="70" aria-hidden="true">ID 3</text></g>
</svg><figcaption>Illustration of what the software draws: boxes, track IDs, a zone and a counting line. Not real footage.</figcaption></figure>"""

def card(kicker, h, p, href=None, more="Learn more"):
    return '<div class="card">%s<h3>%s</h3><p>%s</p>%s</div>' % ('<span class="kicker">%s</span>' % kicker if kicker else "", h, p, '<a class="more" href="%s">%s &rarr;</a>' % (href, more) if href else "")

STEPS = [("Talk", "You tell us what you want to measure, what cameras you have and where the footage may go. An email or a short call is enough."),
         ("Check", "We run a sample of your footage through suitable models and give an honest verdict: realistic, borderline or not worth building."),
         ("Prototype", "We build a first version on your footage so you can watch it work and tell us what is wrong."),
         ("Evaluate", "We measure accuracy and speed on clips the system has not seen, and report the failures next to the successes."),
         ("Deploy", "We package it to run where you need it, with notes your team can follow. You own the code, the model files and the report.")]
def steps_html(): return '<ol class="steps">%s</ol>' % "".join("<li><h3>%s</h3><p>%s</p></li>" % s for s in STEPS)

HOME_FAQ = [
 ("Do I need special cameras?", "Usually not. Most IP cameras, webcams and even recorded files work. What matters more is the angle, the lighting and how big people or objects appear in the frame. We check a sample of your footage before agreeing to anything."),
 ("Does the video have to go to the cloud?", "No. Models can run on a normal PC, a CPU-only box or a small edge device next to the camera, so footage can stay on site. Whether that is fast enough depends on the model and the hardware, and we measure it."),
 ("How accurate will it be?", "It depends on your scene. We will not quote a number before seeing your footage. In the evaluation step you get measured results on your own clips, including the cases where it fails."),
 ("Is the demo footage real?", "No. The demo clips on the live demo and on YouTube are AI-generated, so nobody's real cameras or customers are shown. They show how the software behaves, not results from a customer site."),
 ("Is Easiest Tech a registered company?", "Not yet. It is currently a sole-founder studio run by Maidul Hasan Masum, and we are preparing to register as a company. We will update this site when that is done."),
 ("Can you tell me whether this is worth it before I spend money?", "Yes, that is what the feasibility check is for. If a camera is the wrong tool, or your footage is too poor, we will say so."),
 ("Do you publish prices?", "No. Cost depends on the scope, so there is no price list. After your first note we say what the first step involves and what it costs before you commit to it."),
]
TECH = [
 ("YOLO family", "Object detectors we train, fine-tune and compare, including YOLOv5, YOLOv8 and YOLO11, with RT-DETR as an alternative.", ["what-is-yolo", "choosing-yolo-model-size", "yolov5-vs-yolov8-vs-yolo11", "yolo-vs-rt-detr", "train-yolo-on-a-custom-dataset"]),
 ("OpenCV", "Reading streams and files, drawing overlays and the image handling around the model.", ["opencv-vs-yolo", "opencv-essentials-for-cv-engineers", "read-rtsp-streams-with-opencv"]),
 ("ONNX Runtime", "The common export format and a runtime that works on most hardware.", ["export-yolo-to-onnx", "cpu-only-inference-openvino-onnx-runtime", "onnx-vs-openvino"]),
 ("OpenVINO", "Speed on Intel CPUs, which is often enough to avoid buying a GPU.", ["onnx-vs-openvino", "cpu-only-inference-openvino-onnx-runtime"]),
 ("TensorRT", "Faster inference on NVIDIA GPUs and Jetson devices, with the accuracy cost measured.", ["tensorrt-speedup-guide", "int8-quantization-explained"]),
 ("GStreamer and FFmpeg", "Decoding camera streams efficiently, including hardware decoding on small devices.", ["hardware-video-decoding-on-edge", "read-rtsp-streams-with-opencv"]),
]
def slug_of(n): return n.lower().replace(" ", "-")

def pages_a():
    P = []
    sol_cards = "".join(card("Solution", v["name"], v["short"], "/solutions/%s/" % k) for k, v in SOL.items())
    ind = [("Retail", "/industries/#retail"), ("Workplace safety", "/industries/#workplace-safety"), ("Facilities", "/industries/#facilities"), ("Small manufacturing", "/industries/#small-manufacturing")]
    status = '<div class="notice" style="margin:0;max-width:none"><h3>Where we are today</h3><p>Easiest Tech is a sole-founder studio run by Maidul Hasan Masum, an AI engineer in Singapore. We are preparing to register as a company. We have no customer case studies to show yet, and the demo footage on this site is AI-generated.</p><p><a href="/about/">About us</a> &middot; <a href="/ai-generated-footage/">About the AI-generated footage</a></p></div>'
    body = f"""<div class="hero"><div class="wrap hgrid"><div>
<span class="eyebrow">Computer vision and edge AI</span>
<h1>Video analytics that runs on your own hardware.</h1>
<p class="lead">Easiest Tech turns camera footage into counts, dwell times and alerts for small teams, and puts the result on a PC or small device you control. Fixed scope first. Results measured on your own footage.</p>
<div class="btns"><a class="btn" href="/contact/">Talk to us</a><a class="btn alt" href="{BENCH}">Try the free CV Test Bench</a></div>
<ul class="facts"><li>Runs on site, including CPU-only boxes</li><li>Written scope before any work starts</li><li>You own the code, models and report</li><li>Based in Singapore, UTC+8</li></ul>
</div>{ILLUS}</div></div>
{sec(shead("What we build", "Three kinds of problem, each with a measurable answer. Most start with a feasibility check on a few clips.") + '<div class="grid c3">' + sol_cards + '</div>')}
{sec(shead("How a project runs", "Five short steps. Each ends with something you can look at, and you can stop after any of them.") + steps_html() + '<p style="margin-top:28px"><a href="/how-we-work/">How we work, deliverables and data handling</a></p>', alt=True)}
{sec(shead("Where the technology applies", "These are areas where the same building blocks fit. They are not a list of clients, and we do not claim any.") + '<ul class="chips">' + "".join('<li><a href="%s">%s</a></li>' % (h, n) for n, h in ind) + '</ul>')}
{sec(shead("Tools we use", "Open, widely used building blocks, each with a plain-English guide on our blog.") + '<ul class="chips">' + "".join('<li><a href="/technology/#%s">%s</a></li>' % (slug_of(n), n) for n, _, _ in TECH) + '</ul><p style="margin-top:22px"><a href="/technology/">See the technology page</a></p>', alt=True)}
{sec('<div class="grid c3">' + status + card("Try it", "CV Test Bench", "A free browser app for trying a detection model on a webcam or video file, with tracking, zones and alerts. It runs in the page and nothing is uploaded.", BENCH, "Open the CV Test Bench") + card("Read", "Vision Field Notes", "Our blog: practical guides on dwell time, evaluation, datasets and powering edge devices. The best place to judge how we think about problems.", "/resources/", "Browse guides by topic") + '</div>')}
{sec(shead("Questions we get first") + faq_html(HOME_FAQ), alt=True, wrap=" prose")}
{cta()}"""
    pro = {"@type": "ProfessionalService", "@id": SITE + "/#pro", "name": "Easiest Tech", "url": SITE + "/",
           "description": "Computer vision and edge AI projects for small teams: feasibility checks, proofs of concept, video analytics builds, custom detection models and edge deployment.",
           "email": EMAIL, "image": SITE + "/social-card.png", "logo": SITE + "/logo-512.png", "sameAs": ORG["sameAs"], "parentOrganization": {"@id": ORG_ID}, "founder": {"@id": FOUNDER_ID},
           "address": {"@type": "PostalAddress", "addressLocality":"Singapore","addressCountry":"SG"},
           "knowsAbout": ["People counting", "Dwell time", "Zone alerts", "Edge AI", "Object detection"],
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s[1], "url": SITE + "/services/#" + s[0]}} for s in SERV]}}
    site = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Easiest Tech", "publisher": {"@id": ORG_ID}}
    P.append(dict(path="/", title="Easiest Tech | Computer Vision and Edge AI for Small Teams",
                  desc="Computer vision and edge AI studio in Singapore. People counting, dwell time, zone alerts and models that run on your own hardware. Fixed scope, measured on your footage.",
                  body=body, ld=[ctx(ORG, pro, site, PERSON), faq_ld(HOME_FAQ)]))

    body = phero("Solutions", "Solutions by use case", "Three problems we are set up to solve with a camera, a model and a clear way of checking the result.") + \
        sec('<div class="grid c3">' + sol_cards + '</div><p style="margin-top:30px">Looking for something else, such as a custom detector or a review of an existing pipeline? See <a href="/services/">services</a>.</p>') + cta()
    P.append(dict(path="/solutions/", title="Solutions by Use Case | Easiest Tech", desc="People counting, dwell time and zone alerts, and edge AI deployment: what we build, what we need from you and where the limits are.",
                  body=body, crumbs=[("Solutions", "/solutions/")], ld=[]))

    for k, v in SOL.items():
        path = "/solutions/%s/" % k
        others = "".join('<li><a href="/solutions/%s/">%s</a></li>' % (kk, vv["name"]) for kk, vv in SOL.items() if kk != k)
        body = phero("Solution", v["name"], v["lead"], '<a class="btn" href="%s">Talk to us about this</a><a class="btn alt" href="%s">Try the CV Test Bench</a>' % (mailto("Enquiry: " + v["name"], CHECK), BENCH)) + \
            sec(row("The problem", "".join("<p>%s</p>" % p for p in v["problem"])) +
                row("Our approach", "".join("<p>%s</p>" % p for p in v["approach"]) + "<p><strong>Guides on the blog:</strong></p>" + post_list(v["approach_posts"])) +
                row("What we deliver", ul(v["deliver"])) +
                row("What we need from you", ul(v["need"])) +
                row("Limits, stated plainly", ul(v["limits"])) +
                row("Related", '<ul>%s<li><a href="/services/">Services and typical timelines</a></li><li><a href="/how-we-work/">How we work</a></li></ul>' % others)) + \
            sec(shead("Questions about this") + faq_html(v["faqs"]), alt=True, wrap=" prose") + cta()
        svc = {"@type": "Service", "@id": SITE + path + "#service", "name": v["name"], "serviceType": v["name"], "description": v["short"], "url": SITE + path, "provider": {"@id": ORG_ID}}
        P.append(dict(path=path, title=v["title"], desc=v["desc"], body=body, crumbs=[("Solutions", "/solutions/"), (v["name"], path)], ld=[ctx(svc), faq_ld(v["faqs"])]))

    IND = [
     ("retail", "Retail", "Shops and shop-floor aisles, where footfall and queues are the questions.",
      ["Footfall at the entrance, in and out, by hour", "How long people stay in an aisle or at a display", "An alert when a queue or an aisle stays crowded"],
      "Reflections in glass shopfronts, dense lunchtime crowds and staff who stand in the same spot all day all need testing on the real camera. Camera placement in a shop is often not ideal for counting. Our retail aisle demo scenario shows the dwell-time rule on AI-generated footage."),
     ("workplace-safety", "Workplace safety", "Marked floor zones, walkways and areas people should not enter.",
      ["An alert when a person enters a marked floor zone", "How often a walkway or exclusion zone is entered", "Counts of people in an area at a given time"],
      "This work can prompt a person to look. It is not a safety system and should not replace guards, interlocks or procedures. Our workplace floor-zone demo scenario shows the rule on AI-generated footage."),
     ("facilities", "Facilities", "Offices, car parks, corridors, lobbies and shared spaces.",
      ["Occupancy of a lobby, room or corridor", "Entrance counts to see how a space is actually used", "Dwell time in waiting or shared areas"],
      "Privacy expectations are higher in some indoor spaces. We count and time people; we do not identify them. Check local rules and tell people where cameras are before you ask us to analyse the footage."),
     ("small-manufacturing", "Small manufacturing", "Workshops and small production floors with cameras already in place.",
      ["People entering a zone near a machine or loading area", "Counting items or pallets where they are clearly visible", "Checking whether a station is occupied or empty"],
      "Dust, poor lighting and unusual objects mean a general model may need fine-tuning on your own images. That is a custom model job and is scoped as one, with a held-out evaluation."),
    ]
    blocks = "".join('<div class="row" id="%s"><h2>%s</h2><div><p>%s</p><h4>Questions this can answer</h4>%s<h4>Watch out for</h4><p>%s</p></div></div>' % (i, n, l, ul(u), c) for i, n, l, u, c in IND)
    body = phero("Industries", "Where the technology applies", "Counting, dwell time and zone rules are useful wherever a camera already watches people or objects. These are the four areas we think fit best.") + \
        sec('<div class="notice"><p><strong>These are not clients.</strong> We have no customer case studies yet and we name no customers. This page describes where the technology applies, based on the demo scenarios on our channel and on the founder&#x27;s day-job experience in video analytics for retail, safety, traffic, waste and security.</p></div>' + blocks +
            '<p>Your field is not listed? If a fixed camera can see the thing you care about, a feasibility check will tell you if it is measurable. <a href="/contact/">Describe it to us</a>.</p>') + cta()
    P.append(dict(path="/industries/", title="Industries: Where Computer Vision Applies | Easiest Tech",
                  desc="Where counting, dwell time and zone alerts apply: retail, workplace safety, facilities and small manufacturing. Described as use cases, not as claimed clients.",
                  body=body, crumbs=[("Industries", "/industries/")], ld=[]))

    sb = ""
    for id_, name, summ, get, need, notl, tl in SERV:
        sb += '<div class="svc" id="%s"><h2>%s</h2><p>%s</p><div class="cols"><div><h4>What you get</h4>%s</div><div><h4>What we need from you</h4>%s</div><div><h4>What it does not do</h4>%s</div></div><p style="margin-top:16px"><strong>Typical timeline:</strong> <span class="time">%s</span></p></div>' % (id_, name, summ, ul(get), ul(need), ul(notl), tl)
    body = phero("Services", "What we do, and what each job does not cover", "Six kinds of work, each with a clear question and a measurable answer. Most people start with a feasibility check, because it is the cheapest way to find out whether the idea works.", '<a class="btn" href="/contact/">Talk to us</a>') + \
        sec('<div class="notice"><p><strong>About timelines.</strong> The ranges below are what jobs of this kind usually take once we have what we need from you. They are not promises. Before any work starts we send a written scope with a timeline for your job. There is no price list, because cost follows scope. We state the cost in that scope, before you commit.</p></div>' + sb) + \
        cta("Not sure which one you need?", "Describe your cameras and your question. We will tell you which step makes sense first, or that none does.")
    svcs = [{"@type": "Service", "@id": SITE + "/services/#" + s[0], "name": s[1], "serviceType": "Computer vision and edge AI", "description": s[2], "url": SITE + "/services/#" + s[0], "provider": {"@id": ORG_ID}} for s in SERV]
    P.append(dict(path="/services/", title="Services: Feasibility to Deployment | Easiest Tech",
                  desc="Feasibility checks, proofs of concept, video analytics builds, custom detection models, edge deployment and reviews. What you get, what we need, and what each does not cover.",
                  body=body, crumbs=[("Services", "/services/")], ld=[ctx(*svcs)]))

    body = phero("How we work", "Small steps, written scope, results you can repeat", "Each step ends with something you can look at and decide on. You can stop after any of them.") + \
        sec(shead("Five steps") + steps_html()) + \
        sec(row("What an engagement looks like", "<p>Work is done by the founder, so you deal with the person doing it. Communication is by email, with a short call when it helps. Everything is in English, during UTC+8 hours with some overlap with Europe and Australia.</p><p>Before work starts we send a written scope: what is being built, how it will be judged, the timeline and the cost. Nothing is charged before you agree to it. Changes to the scope are agreed in writing too.</p>", "engagement") +
            row("What you receive", ul(["The code, the model files and the report. They are yours.", "Evaluation results from runs you can repeat on your own hardware", "Setup and run notes your team can follow", "A plain-language report with failures listed next to successes"]) + "<p>On handover documents see " + B("handover-documentation-for-cv-systems") + " and " + B("writing-results-reports-for-clients") + ".</p>", "deliverables") +
            row("Handover", "<p>At the end you get a handover note covering how to install, run, restart and update the system, what the settings mean, and what we saw fail. We answer questions about the handover after delivery. Ongoing support would be a separate agreement.</p>", "handover") +
            row("How we agree what good looks like", "<p>Before building we agree a measurable target with you, for example the error allowed on an hourly count, measured on named clips. See " + B("agree-a-measurable-target-with-a-client") + ". If a project is a poor fit we say so, as described in " + B("turning-down-a-computer-vision-project") + ".</p>", "targets"), alt=True) + \
        sec('<div id="data-handling-and-security">' + shead("Data handling and security", "These are our current practices, as a one-person studio. We only state what we can keep. If your requirements are stricter, ask before sending anything.") +
            '<div class="grid">' + card("Footage", "Handled on request only", "We ask for short sample clips, not full archives. Please blur or leave out anything you are not allowed to share.") +
            card("Use", "For your project only", "Footage you send is used for your project and nothing else. We do not sell it or share it with other companies.") +
            card("Deletion", "Deleted at project end", "We delete your footage and files when the project ends, unless you ask us to keep them. You can ask for deletion at any time.") +
            card("Confidentiality", "NDA on request", "We will sign a reasonable NDA before you send anything sensitive. Ask when you first write.") +
            card("Access", "No camera logins", "Please do not send passwords or camera login details. The first steps use clips you send, so no live access is needed.") +
            card("On site", "Footage can stay on your side", "Where footage may not leave your site, we can plan the work around that and test on a small blurred sample.") + '</div>' +
            '<p class="small" style="margin-top:22px">We hold no security certification. See also the <a href="/privacy/">privacy page</a>.</p></div>') + cta()
    P.append(dict(path="/how-we-work/", title="How We Work: Process, Handover and Data Handling | Easiest Tech",
                  desc="Five steps from first note to deployment, what you receive at handover, and how we handle footage: on request, used for your project only, deleted at project end, NDA on request.",
                  body=body, crumbs=[("How we work", "/how-we-work/")], ld=[]))
    P.append(dict(path="/process/", title="How we work | Easiest Tech", desc="This page moved to /how-we-work/.", noindex=True, skip_sitemap=True,
                  head='<meta http-equiv="refresh" content="0; url=/how-we-work/">',
                  body='<div class="wrap prose" style="padding:60px 20px"><h1>This page has moved</h1><p>Go to <a href="/how-we-work/">How we work</a>.</p></div>'))

    tb = "".join('<div class="row" id="%s"><h2>%s</h2><div><p>%s</p><p><strong>Guides on the blog:</strong></p>%s</div></div>' % (slug_of(n), n, d, post_list(p)) for n, d, p in TECH)
    more = ["botsort-vs-bytetrack", "object-tracking-bytetrack-explained", "raspberry-pi-vs-jetson-orin-nano", "yolo-on-raspberry-pi-5", "raspberry-pi-ai-kit-hailo", "dockerize-a-computer-vision-app"]
    body = phero("Technology", "The tools we use", "Open, widely used building blocks. Every tool listed here has at least one guide on our blog, so you can see how we think about it before you hire us.") + \
        sec(tb + row("Also covered", "<p>Trackers (ByteTrack and BoT-SORT), small boards (Raspberry Pi 5, Jetson Orin Nano, Hailo) and packaging with Docker.</p>" + post_list(more), "also")) + \
        sec('<div class="notice" style="margin:0"><p><strong>Choosing, not collecting.</strong> We pick the tool by testing on your footage and your hardware, then report the numbers. A tool is on this page because we have written about it, not because every job needs it.</p></div>', alt=True) + cta()
    P.append(dict(path="/technology/", title="Technology: YOLO, OpenCV, ONNX Runtime, OpenVINO, TensorRT | Easiest Tech",
                  desc="The tools behind our computer vision work: YOLO family, OpenCV, ONNX Runtime, OpenVINO, TensorRT, GStreamer and FFmpeg, each with a plain-English guide.",
                  body=body, crumbs=[("Technology", "/technology/")], ld=[]))
    return P
