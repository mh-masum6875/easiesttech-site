"""Copy and page definitions. Only facts from the existing site, mhmasum.dev and blog.mhmasum.dev."""
from engine import *

TITLES = {}
for ln in (ROOT / "tools" / "blog_titles.txt").read_text(encoding="utf-8").splitlines():
    u, t = ln.split("|", 1)
    TITLES[u.rstrip("/").rsplit("/", 1)[1]] = t

def B(slug, label=None):
    assert slug in TITLES, slug
    return '<a href="%s/posts/%s/">%s</a>' % (BLOG, slug, e(label or TITLES[slug]))

def post_list(slugs):
    return '<ul class="posts">%s</ul>' % "".join("<li>%s</li>" % B(s) for s in slugs)

def ul(items): return "<ul>%s</ul>" % "".join("<li>%s</li>" % i for i in items)
def row(h, inner, id=None): return '<div class="row"%s><h2>%s</h2><div>%s</div></div>' % (' id="%s"' % id if id else "", h, inner)
def sec(inner, alt=False, id=None, wrap=""):
    return '<section%s%s><div class="wrap%s">%s</div></section>' % (' class="alt"' if alt else "", ' id="%s"' % id if id else "", wrap, inner)
def shead(h, p=""): return '<div class="shead"><h2>%s</h2>%s</div>' % (h, "<p>%s</p>" % p if p else "")
def phero(eyebrow, h1, lead, btns=""):
    return '<div class="phero"><div class="wrap"><span class="eyebrow">%s</span><h1>%s</h1><p class="lead">%s</p>%s</div></div>' % (eyebrow, h1, lead, '<div class="btns">%s</div>' % btns if btns else "")
def faq_html(faqs): return "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), a) for q, a in faqs)
def cta(h="Have cameras and a question?", p="Send a short note about your setup and what you want to measure. A sample clip or photo helps. We will reply with an honest view on whether it is worth building.", alt=True):
    return sec('<div class="band cta-band"><h2>%s</h2><p>%s</p><div class="btns"><a class="btn" href="%s">Email us</a><a class="btn alt" href="/contact/">What to include</a></div></div>' % (h, p, ENQ), alt=False)

CHECK = """Hi,

I'd like to ask about a project.

Name and company:

About the cameras
- How many cameras, and indoors or outdoors:
- Roughly how high they are mounted and what they point at:
- Live stream (RTSP or similar) or recorded files:

What you want measured
- The question in one sentence (for example: how many people come in per hour):
- What a useful answer looks like, and what it would change for you:

Sample footage
- A few short clips from the real camera, in different lighting if possible
- Please blur or leave out anything you are not allowed to share

Where it has to run
- Existing PC or server, a small device, or open:
- Whether video is allowed to leave the site:

Timing
- Any date you are working towards:

Thanks,
"""
ENQ = mailto("Enquiry: video analytics project", CHECK)

ORG_ID = SITE + "/#org"
FOUNDER_ID = SITE + "/about/#maidul"
SAMEAS = [YT, GH, FB, BLOG + "/", PERSONAL + "/"]
ORG = {"@type": "Organization", "@id": ORG_ID, "name": "Easiest Tech", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/logo-512.png", "width": 512, "height": 512},
       "email": EMAIL, "description": "A small computer vision and edge AI studio: people counting, dwell time, zone alerts and on-device deployment.",
       "founder": {"@id": FOUNDER_ID}, "address": {"@type": "PostalAddress", "addressLocality": "Kuala Lumpur", "addressCountry": "MY"},
       "sameAs": SAMEAS, "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "availableLanguage": "English"}}
PERSON = {"@type": "Person", "@id": FOUNDER_ID, "name": "Maidul Hasan Masum", "jobTitle": "AI engineer, founder of Easiest Tech",
          "url": SITE + "/about/", "worksFor": {"@id": ORG_ID},
          "address": {"@type": "PostalAddress", "addressLocality": "Kuala Lumpur", "addressCountry": "MY"},
          "knowsAbout": ["Computer vision", "Object detection", "Edge AI", "Video analytics"],
          "sameAs": [PERSONAL + "/", GH, "https://www.linkedin.com/in/mhmasum6875", "https://scholar.google.com/citations?user=vjshqTUAAAAJ"]}
def ctx(*objs): return {"@context": "https://schema.org", "@graph": list(objs)}

# ---------------------------------------------------------------- solutions
SOL = {
 "people-counting": dict(
  name="People counting", short="How many people come in, go out or are in a space, counted from a camera you already have.",
  title="People Counting from Camera Footage | Easiest Tech",
  desc="Count people entering, leaving or occupying a space using a camera and a detector plus tracker, evaluated on your own footage before you rely on it.",
  lead="Count people who cross a line or stay in a zone, using a camera that is already on the wall. Every number is checked against a hand count of your own clips first.",
  problem=["You want to know how many people come through a door, pass along a corridor or are in a room at a given time. Counting by hand covers a few hours at best, and the result is only as good as whoever was watching.",
           "A camera can count all day. It only works if the counting rule suits the scene, so most of the effort goes into choosing the rule and checking it, not into the model itself."],
  approach=["We detect people in each frame, track them from frame to frame, and count a person when their track crosses a line you draw, or count the tracks inside a zone for occupancy.",
            "Tracker mistakes are the usual cause of wrong counts, so we choose the line position and analysis frame rate to keep track IDs stable, and use counting rules that tolerate the occasional ID switch.",
            "We then score the result by events on clips the system has not seen: each in and out compared with a hand count, with the misses shown to you, not hidden in an average."],
  approach_posts=["people-counting-line-crossing", "tracker-id-switches-and-double-counting", "how-many-fps-does-analytics-need", "evaluate-video-analytics-by-events"],
  deliver=["Counting software that reads your streams or recorded files", "Lines and zones you can move without editing code", "A log of counts per time interval, in a format agreed in the scope", "A measured evaluation on your own clips, with the failure cases listed", "Setup and run notes your team can follow"],
  need=["A few short clips from the real camera, in different lighting if possible", "The question in one sentence, and what you would do with the answer", "A hand count for some of the clips, or someone who can say what the right count is", "Where it will run, and whether video is allowed to leave the site"],
  limits=["Dense crowds and people who overlap heavily are hard for any camera. We test for it and tell you where it breaks.", "Camera position matters a lot. A high, slightly angled view is easier than a low, side-on one.", "We do not quote an accuracy figure before seeing your footage.", "This work counts people. It does not identify who anyone is.", "Do not use a camera count as the only source where a wrong number could put someone at risk."],
  faqs=[("How accurate is camera people counting?", "It depends on the scene: camera angle, lighting, how crowded it gets and how large people appear in the frame. We do not quote a number before seeing your footage. In the evaluation step you get measured in and out counts on your own clips, including the cases where it is wrong."),
        ("Can it count people from an existing CCTV camera?", "Often yes. Most IP cameras and recorded files work. What matters more than the make is the mounting height, the angle and the lighting, so we check a sample of your footage before agreeing to anything."),
        ("Does it identify who the people are?", "No. Counting only needs to know that a person is there and where they move. The work described here does not identify individuals.")]),
 "dwell-time-and-zone-alerts": dict(
  name="Dwell time and zone alerts", short="How long people stay in an area, and an alert when someone enters or stays in a marked zone.",
  title="Dwell Time and Zone Alerts from Video | Easiest Tech",
  desc="Measure how long people stay in an aisle or area, and raise alerts when someone enters or lingers in a marked zone. Rules are tuned and tested on your footage.",
  lead="Measure how long people stay in an area, or get an alert when someone enters or lingers in a zone you marked. Rules are tuned on your footage, not guessed.",
  problem=["Two questions come up again and again. How long do people stay in this aisle, queue or waiting area? And can we be told when someone is somewhere they should not be, or has been there too long?",
           "Both sound simple. In practice, a person hidden behind a shelf for two seconds can split one visit into two, and an alert that fires at the wrong time of day is soon ignored."],
  approach=["We detect and track people, and treat a visit as a track that stays inside a zone. We set a minimum time and a gap tolerance, so a short occlusion does not end a visit.",
            "Dwell time is reported as medians and percentiles, not just an average, because a few long visits distort an average badly.",
            "Alert rules combine the zone, a time limit and, where useful, the time of day. We build in debug overlays so you can see why an alert fired, then tune against false alarms using your own quiet and busy footage."],
  approach_posts=["dwell-time-in-video-analytics", "zone-intrusion-and-dwell-time", "designing-alert-rules", "reduce-false-alarms-in-production", "alerts-at-the-wrong-time-of-day"],
  deliver=["Zones you can redraw without editing code", "A visit log: zone, start, end and duration", "Alert rules with time limits and schedules, sent where you choose (a log, an email or a webhook, agreed in the scope)", "A measured evaluation on your own clips, with false alarms and missed events listed", "Setup and run notes"],
  need=["Clips that cover quiet and busy periods, and day and night if relevant", "A frame with the zone drawn on it", "Your definition of a visit, and of an alert worth sending", "Who will respond to alerts, and how fast"],
  limits=["Dwell figures move with occlusion and ID switches. We report how stable they are on your clips.", "An alert is not a guarantee. Treat it as a prompt for a person, not a replacement for one.", "This is not a safety system. Where a missed event could injure someone, keep the existing safeguards.", "If a camera is bumped, dirtied or moved, zones no longer line up. We can add a check for that, which is scoped separately.", "Night footage and infrared switching need their own test clips."],
  faqs=[("Can it alert me when someone enters a restricted area?", "Yes, as a rule on top of a detector and a tracker: enter a marked zone, or stay in it longer than a set time. Whether it is reliable enough depends on your camera and lighting, which is why we test on your clips first."),
        ("Why report median dwell time and not the average?", "A few very long visits can pull an average far from what most people do. Medians and percentiles describe the typical visit and the long tail separately."),
        ("How do you keep false alarms down?", "By tuning on your own footage, including empty and busy periods, adding time-of-day rules where they help, and showing the cases that fired wrongly so the rules can be changed with evidence.")]),
 "edge-ai-deployment": dict(
  name="Edge AI deployment", short="Get a model running on a CPU-only box or small device next to the camera, within your speed and power limits.",
  title="Edge AI Deployment: ONNX, OpenVINO, TensorRT | Easiest Tech",
  desc="Convert and tune a detection model to run on a CPU-only box or a small device, with speed and accuracy measured before and after on the target hardware.",
  lead="Make a model that works on a development PC run on a CPU-only box or small device next to the camera, with speed, memory and accuracy measured on that device.",
  problem=["A model that runs well on a developer's machine often does not fit the box that will sit next to the camera. It is too slow, runs hot, runs out of memory, or the power supply cannot keep up.",
           "Sometimes the footage is not allowed to leave the site at all, which rules out the cloud and makes the on-site device the whole system."],
  approach=["We start by measuring on the target device: frames per second, latency and memory with your real stream, not a benchmark clip.",
            "We then convert the model to a format that suits the hardware: ONNX Runtime as the common route, OpenVINO for Intel CPUs, TensorRT for NVIDIA GPUs and Jetson devices. We tune input size, model size and, where it pays off, quantization.",
            "Accuracy is measured again after every change, so you see what each speed gain cost. We also cover the unglamorous parts: video decoding, power and cooling, restart behaviour for unattended boxes, and how a model is updated later."],
  approach_posts=["export-yolo-to-onnx", "cpu-only-inference-openvino-onnx-runtime", "tensorrt-speedup-guide", "hardware-video-decoding-on-edge", "watchdogs-for-unattended-edge-boxes", "size-a-power-supply-for-an-edge-ai-device"],
  deliver=["The model converted and tuned for your target hardware", "Speed, memory and accuracy measured before and after, on the target device", "Install notes for the device", "Notes on restarts, health checks and how to update the model", "The scripts used for the measurements, so you can repeat them"],
  need=["The model, or its training code", "Access to the target device, or its exact specification", "Your limits for speed, power and memory", "Details of the camera stream: codec, resolution and frame rate"],
  limits=["We cannot make an unsuitable model fast. Sometimes a smaller or different model is the honest answer.", "Quantization can cost accuracy. We measure it and you decide.", "Speed figures belong to the device we tested, not to similar-looking ones.", "We do not supply hardware, and this is not a round-the-clock monitoring service."],
  faqs=[("Does the video have to go to the cloud?", "No. Models can run on a normal PC, a CPU-only box or a small edge device next to the camera, so footage can stay on site. Whether that is fast enough depends on the model and the hardware, and we measure it."),
        ("Which should I use, ONNX Runtime, OpenVINO or TensorRT?", "It depends on the hardware. ONNX Runtime works almost everywhere, OpenVINO is aimed at Intel CPUs and TensorRT at NVIDIA GPUs. We benchmark the candidates on your device and report the numbers."),
        ("Can you work with hardware I already own?", "Usually, if we can reach it or get its exact specification. We tell you early if the device is too small for the job.")]),
}

# ---------------------------------------------------------------- services
SERV = [
 ("feasibility-check", "Feasibility check", "We test your sample footage and tell you honestly whether the idea is realistic, and what would help if it is not.",
  ["A short written verdict: realistic, borderline or not worth building", "Which camera angle, lighting or resolution changes would matter most", "A rough plan and a scoped quote for the next step, if there is one"],
  ["A few short clips from the real camera", "The question you want answered, in your own words", "Whether video may leave your site"],
  ["It does not promise an accuracy number. We try your footage and report what we saw, including the failures", "It is not a build. You get an opinion backed by tests, not software"], "2 to 5 working days after we receive the clips"),
 ("proof-of-concept", "Proof of concept", "A working prototype running on your footage, so you decide from something you can watch and not from a pitch.",
  ["A prototype that processes your clips and shows the result (counts, zones, alerts or similar)", "Measured results on a held-back set of your clips, with failure cases shown", "A written note on what would change before it could run for real"],
  ["Enough representative footage, including the awkward cases", "Someone who can tell us what a correct count or alert looks like", "A clear list of what you want it to measure"],
  ["It is not production software. No monitoring, user accounts or round-the-clock running", "It does not carry over to cameras we have not seen"], "1 to 3 weeks, depending on how varied the footage is"),
 ("video-analytics-build", "Video analytics build", "Counting, zones, dwell time, direction and alerts from camera feeds, with the awkward cases planned for.",
  ["Software that reads your streams or files and produces counts, events and alerts", "Setup notes and a way to change zones and rules without editing code", "A measured evaluation on your own footage and notes your team can follow"],
  ["Access to the cameras or a recorded sample for each position", "The hardware it will run on, or a note on what you have", "A named person who can confirm what is correct in the first weeks"],
  ["It does not include buying or installing cameras", "It does not guarantee accuracy in conditions we have not tested, such as new lighting or a moved camera", "It does not replace a person where a missed event has serious consequences"], "3 to 8 weeks, mostly set by the number of cameras and how hard the scene is"),
 ("custom-detection-models", "Custom detection models", "Train and tune a detector on your own images, with a report on where it works and where it fails.",
  ["Trained model files in the formats you need (for example PyTorch and ONNX)", "A held-out evaluation with per-class results and the main failure cases", "The training configuration so the run can be repeated"],
  ["Images or video of the objects, in the conditions where they will be seen", "Labels, or budget and time for labelling them", "A definition of what counts as correct"],
  ["It does not fix a dataset that does not show the real scene", "It does not include collecting data on site"], "1 to 3 weeks if labelled data exists; longer if labelling is part of the job"),
 ("edge-deployment", "Edge deployment", "Make a model smaller and faster so it runs on a CPU-only box or a low-power device within your limits.",
  ["The model converted and tuned for your target hardware (for example ONNX, OpenVINO or TensorRT)", "Speed, memory and accuracy measured before and after, on the target device", "Install notes for the device"],
  ["The model, or its training code", "Access to the target device, or its exact specification", "Your limits for speed, power and memory"],
  ["It does not make an unsuitable model fast. Sometimes a different model is the answer", "It does not include supplying hardware"], "1 to 3 weeks, depending on the device and how much accuracy you can trade"),
 ("review-and-second-opinion", "Review and second opinion", "A look at your metrics, data or plan before you spend more on them.",
  ["A written review with a ranked list of issues and fixes", "Checks on label quality, format conversions and how accuracy was measured", "A short call to go through it"],
  ["Your evaluation code or results, a sample of the dataset, and a description of the pipeline", "Read access only; we do not need production access"],
  ["It does not include carrying out the fixes unless you ask for that as a separate job", "It does not re-train your models"], "2 to 5 working days"),
]
