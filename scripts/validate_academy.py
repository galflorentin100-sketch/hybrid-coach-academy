#!/usr/bin/env python3
"""Release checks for the rebuilt Hybrid Coach Academy."""
from __future__ import annotations
import json, pathlib, re, subprocess, sys, tempfile
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
CONTENT = ROOT / "content"
ACADEMY = ROOT / "academy"
errors: list[str] = []

class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.details_open = 0
        self.details_close = 0
        self.screens: list[str] = []
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"])
        if tag == "details":
            self.details_open += 1
        if tag == "button" and values.get("data-screen"):
            self.screens.append(values["data-screen"])
    def handle_endtag(self, tag):
        if tag == "details":
            self.details_close += 1

if not INDEX.exists():
    errors.append("Main app index.html is missing")
    html = ""
else:
    html = INDEX.read_text(encoding="utf-8")

parser = AuditParser()
parser.feed(html)
duplicates = sorted({x for x in parser.ids if parser.ids.count(x) > 1})
if duplicates:
    errors.append("Duplicate HTML IDs: " + ", ".join(duplicates))
if parser.details_open != parser.details_close:
    errors.append(f"Unbalanced details elements: {parser.details_open} open, {parser.details_close} close")
if html.count("<html") != 1 or html.count("</html>") != 1 or html.count("<body") != 1 or html.count("</body>") != 1:
    errors.append("The app must be one complete HTML document")
if 'aria-label="ניווט ראשי"' not in html or not {"learn", "test", "lab"}.issubset(set(parser.screens)):
    errors.append("The three primary modes must be directly accessible from the header")
if 'id="resume-action"' not in html or "function resumeLesson()" not in html or 'onclick="resumeLesson()"' not in html:
    errors.append("Home resume action is not wired to resumeLesson()")

# Curriculum and content integrity.
course_files = {
    "phys": "physiology-core.json",
    "found": "training-science-core.json",
    "biomech": "biomechanics-core.json",
    "strength": "strength-core.json",
    "endurance": "endurance-core.json",
    "hybrid": "hybrid-core.json",
    "special": "special-core.json",
    "coach": "coaching-core.json",
    "nutrition": "nutrition-core.json",
    "research": "research-core.json",
    "systems": "systems-core.json",
}
if len(course_files) != 11 or "systems-core.json" not in html:
    errors.append("All 11 academy courses, including body systems, must be connected to the UI")
unit_count = question_count = deep_dive_count = reference_count = 0
for course_id, filename in course_files.items():
    path = CONTENT / filename
    if not path.exists():
        errors.append(f"Missing content file for {course_id}: {filename}")
        continue
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"Invalid JSON in {filename}: {exc}")
        continue
    if data.get("courseId") != course_id:
        errors.append(f"{filename}: courseId does not match {course_id}")
    units = data.get("units")
    if not isinstance(units, list) or not units:
        errors.append(f"{filename}: no learning units")
        continue
    unit_count += len(units)
    seen_units = set()
    for unit in units:
        uid = unit.get("id", "")
        if not uid or uid in seen_units:
            errors.append(f"{filename}: missing or duplicate unit id {uid!r}")
        seen_units.add(uid)
        for field in ("title", "objectives", "prerequisites", "sections", "coach", "case", "evidence", "questions"):
            if not unit.get(field):
                errors.append(f"{filename}/{uid}: missing {field}")
        slides = unit.get("deepDive")
        if not isinstance(slides, list) or not slides:
            errors.append(f"{filename}/{uid}: missing deep-dive teaching sections")
        else:
            deep_dive_count += len(slides)
            for slide in slides:
                if not slide.get("title") or not slide.get("body") or not slide.get("application"):
                    errors.append(f"{filename}/{uid}: incomplete deep-dive section")
        refs = unit.get("references")
        if not isinstance(refs, list) or not refs:
            errors.append(f"{filename}/{uid}: missing learning references")
        else:
            reference_count += len(refs)
            for ref in refs:
                if not ref.get("title") or not ref.get("kind") or not ref.get("note") or not str(ref.get("url", "")).startswith("https://"):
                    errors.append(f"{filename}/{uid}: incomplete or non-HTTPS reference")
        qids = set()
        for q in unit.get("questions", []):
            question_count += 1
            qid = q.get("id", "")
            if not qid or qid in qids:
                errors.append(f"{filename}/{uid}: missing or duplicate question id {qid!r}")
            qids.add(qid)
            if not q.get("q") or not isinstance(q.get("a"), list) or len(q["a"]) < 3:
                errors.append(f"{filename}/{uid}: malformed question {qid}")
                continue
            if not isinstance(q.get("c"), int) or q["c"] < 0 or q["c"] >= len(q["a"]):
                errors.append(f"{filename}/{uid}: invalid answer index for {qid}")
            if not q.get("e"):
                errors.append(f"{filename}/{uid}: missing explanation for {qid}")
if unit_count < 110 or question_count < 376 or deep_dive_count < 100 or reference_count < 200:
    errors.append(f"Learning library is incomplete: {unit_count} units, {question_count} questions, {deep_dive_count} deep dives, {reference_count} references")

# Anatomy catalogue and curated profiles.
catalog_path = CONTENT / "anatomy-structures.json"
if not catalog_path.exists():
    errors.append("Missing anatomy structure catalogue")
else:
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        if len(catalog) != 634:
            errors.append(f"Expected 634 anatomy structures, found {len(catalog)}")
        names = [x.get("name") for x in catalog]
        if len(names) != len(set(names)):
            errors.append("Anatomy catalogue contains duplicate names")
        for item in catalog:
            if any(not item.get(k) for k in ("name", "layer", "side", "source")):
                errors.append(f"Incomplete anatomy catalogue entry: {item.get('name')}")
                break
    except Exception as exc:
        errors.append(f"Invalid anatomy catalogue: {exc}")

profile_count = 0
profile_start = html.find("const anatomyProfiles=[")
profile_end = html.find("function renderAnatomyProfile", profile_start)
if profile_start < 0 or profile_end < 0:
    errors.append("Curated anatomy profile registry is missing")
else:
    region = html[profile_start:profile_end]
    names = re.findall(r"""(?:\"name\"|name)\s*:\s*[\"']([^\"']+)[\"']""", region)
    profile_count = len(set(names))
    if profile_count < 67:
        errors.append(f"Expected at least 67 unique anatomy profiles, found {profile_count}")
    if "seenProfileNames" not in region:
        errors.append("Anatomy profile registry must deduplicate repeated names")
if "function buildAnatomyQuestions()" not in html or ".concat(buildAnatomyQuestions())" not in html:
    errors.append("Curated anatomy profiles must feed the Test question bank")

muscle_path = ACADEMY / "data" / "muscles.json"
if not muscle_path.exists():
    errors.append("Missing rig muscle vocabulary")
else:
    try:
        muscle_data = json.loads(muscle_path.read_text(encoding="utf-8"))
        if len(muscle_data.get("muscles", [])) < 90 or len(muscle_data.get("parts", [])) < 100:
            errors.append("Rig muscle vocabulary is incomplete")
    except Exception as exc:
        errors.append(f"Invalid rig muscle vocabulary: {exc}")

# The same single 3D stage is physically moved between the home preview and lab.
for token in ('id="anatomy-stage"', 'id="anatomy-canvas"', 'id="anatomy-stage-slot"', 'id="hero-model-slot"', 'id="lab-model-slot"'):
    if token not in html:
        errors.append("Shared anatomy stage is missing " + token)
if html.count('id="anatomy-stage"') != 1 or html.count('id="anatomy-canvas"') != 1:
    errors.append("There must be exactly one 3D anatomy stage and one canvas")
if '<model-viewer' in html or 'id="home-anatomy-preview"' in html:
    errors.append("Do not load a second model viewer or duplicate home model")
if "function placeAnatomyStage(destination)" not in html or "placeAnatomyStage('home')" not in html or "placeAnatomyStage(id)" not in html:
    errors.append("The shared stage must move between home and lab")
if "touch-action:none" not in html or "pointercancel" not in html or "moved>6" not in html or "OrbitControls" not in html or "Raycaster" not in html:
    errors.append("The 3D stage must support touch rotation, zoom, and tap-versus-drag selection")
if "layerIndices={both:originalIndex,muscles:indexAttribute(muscleIndices),skeleton:indexAttribute(skeletonIndices)}" not in html:
    errors.append("Muscle and skeleton view modes must filter the actual 3D geometry")
if "function anatomyIsolateSelected()" not in html or "function anatomyShowAll()" not in html:
    errors.append("The anatomy lab must isolate a selected muscle and restore all layers")
if "function setAnatomyMode(mode)" not in html or "window.setAnatomyMode?.('motion')" not in html or "window.setAnatomyMode?.('structure')" not in html:
    errors.append("Structure and movement cross-links are missing")
if "CC BY-SA 4.0" not in html or "BodyParts3D" not in html or "Z-Anatomy" not in html or "HEATSY-NOTICE.md" not in html:
    errors.append("Visible model attribution and licence link are missing")

# Movement and exercise registries must stay complete and connected to the 3D rig.
movement_start = html.find("const movementData={")
exercise_start = html.find("const exerciseData={", movement_start)
profile_function = html.find("function showMovementAnalysis", exercise_start)
if min(movement_start, exercise_start, profile_function) < 0:
    errors.append("Movement or exercise analysis registry is missing")
else:
    movement_region = html[movement_start:exercise_start]
    exercise_region = html[exercise_start:profile_function]
    movement_ids = set(re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*):\s*\{", movement_region, flags=re.M))
    exercise_ids = set(re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*):\s*\{", exercise_region, flags=re.M))
    if len(movement_ids) < 20:
        errors.append(f"Expected at least 20 movement analyses, found {len(movement_ids)}")
    if len(exercise_ids) < 25:
        errors.append(f"Expected at least 25 exercise analyses, found {len(exercise_ids)}")
if "function movementPreset(id)" not in html or "function exercisePreset(id)" not in html:
    errors.append("Movement and exercise demonstrations must have rigged pose mappings")
if "function applyPose(preset,t)" not in html or "baseQuaternions" not in html:
    errors.append("Movement playback must animate the shared skinned rig")
if 'id="lab-topic-select"' not in html or 'id="movement-demo-play"' not in html or 'id="movement-demo-scrub"' not in html or 'id="motion-speed"' not in html:
    errors.append("The unified movement/exercise selector and playback controls are incomplete")
if "aria-pressed" not in html or "scrub.disabled=!skin||!currentPreset" not in html:
    errors.append("Playback state and rig-dependent scrub controls must be accessible")
if 'class="biomech-deep"' not in html or "const advancedTable=renderRows(rows.slice(7,14)" not in html or 'data-table-reveal aria-expanded="false"><span hidden>' not in html:
    errors.append("Advanced biomechanics must be progressively disclosed with active recall")

# Learning, revision, quiz, and print experience.
for token in ("function resumeLesson()", "lastPage:lessonPageIndex", "Number(state.lastPage)", "lessonLoadToken", "requestToken!==lessonLoadToken"):
    if token not in html:
        errors.append("Reader persistence/resume requirement missing: " + token)
if '<details class="reader-sidebar"' not in html or "window.matchMedia('(min-width: 901px)')" not in html:
    errors.append("Reader contents must collapse on mobile and open on desktop")
if "reader-print-document" not in html or "reader-print-page" not in html or "function printLesson()" not in html:
    errors.append("Chapter print/PDF view is missing")
if "data-learning-choice" not in html or "scheduleReview('unit:'+currentUnit.id)" not in html or "function scheduleReview(key)" not in html:
    errors.append("Lesson active recall must connect to spaced review")
if "reviewState" not in html or "function updateReviewCount()" not in html:
    errors.append("Spaced-review queue is missing")
for token in ('id="quiz-progress-fill"', "answerOrder=q.a.map", "correct-answer", "function retryCurrentQuiz()", "quiz-result-actions", "course-progress-caption", "course-completion"):
    if token not in html:
        errors.append("Quiz/progress requirement missing: " + token)
if "btns.forEach((button,index)" not in html:
    errors.append("Quiz answers must lock and reveal the correct choice")
if "function buildAnatomyQuestions()" not in html:
    errors.append("Anatomy recall questions are missing")

# Honest fallback when WebGL or a remote module cannot load.
if "function initAnatomySearchFallback()" not in html or "window.anatomySearchModuleReady=true" not in html:
    errors.append("Anatomy search fallback must not depend on the 3D engine")
if "הניתוח העיוני נשאר זמין" not in html or "ניתוח אנטומי ותנועתי זמין" not in html:
    errors.append("3D failure mode must preserve search and explain the non-animated analysis")
if "if(scrub)scrub.disabled=true" not in html or "if(layer)layer.disabled=true" not in html:
    errors.append("3D-only controls must disable when the rig is unavailable")

# Per-course progress and the legacy fallback.
if "course-progress-caption" not in html or "course-completion" not in html:
    errors.append("Course list must show per-course completion")
manifest_path = ROOT / "manifest.webmanifest"
if not manifest_path.exists() or '<link rel="manifest" href="./manifest.webmanifest">' not in html:
    errors.append("Installable app manifest is missing")
else:
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("display") != "standalone" or manifest.get("start_url") != "./":
            errors.append("App manifest must launch in standalone mode at the root")
        if not (ROOT / "academy" / "icon.svg").exists():
            errors.append("App icon is missing")
    except Exception as exc:
        errors.append(f"Invalid app manifest: {exc}")

if not (ROOT / "legacy.html").exists():
    errors.append("Previous app fallback legacy.html is missing")
academy_redirect = ACADEMY / "index.html"
if not academy_redirect.exists() or "../" not in academy_redirect.read_text(encoding="utf-8"):
    errors.append("The former /academy/ URL must redirect to the root app")
for path in ("./content/", "./academy/data/muscles.json", "academy/assets/HEATSY-NOTICE.md"):
    if path not in html:
        errors.append("Root-relative asset/content path missing: " + path)

# Syntax-check every inline script with Node on the runner.
scripts = re.findall(r"<script\b([^>]*)>([\s\S]*?)</script\s*>", html, flags=re.I)
checked = 0
for attrs, source in scripts:
    if re.search(r"\bsrc\s*=", attrs, flags=re.I) or re.search(r"""\btype\s*=\s*[\"']importmap[\"']""", attrs, flags=re.I) or not source.strip():
        continue
    is_module = re.search(r"""type\s*=\s*[\"']module[\"']""", attrs, flags=re.I)
    suffix = ".mjs" if is_module else ".js"
    with tempfile.NamedTemporaryFile("w", suffix=suffix, encoding="utf-8", delete=False) as handle:
        handle.write(source)
        temp_path = pathlib.Path(handle.name)
    result = subprocess.run(["node", "--check", str(temp_path)], text=True, capture_output=True)
    temp_path.unlink(missing_ok=True)
    checked += 1
    if result.returncode:
        errors.append(f"Inline {'module' if is_module else 'classic'} script syntax error:\n{result.stderr.strip()}")

if errors:
    print("ACADEMY VALIDATION FAILED")
    for error in errors:
        print(" - " + error)
    sys.exit(1)
print(f"ACADEMY VALIDATION PASSED — {len(course_files)} courses, {unit_count} units, {question_count} authored questions, {profile_count} anatomy profiles, {checked} inline scripts.")
