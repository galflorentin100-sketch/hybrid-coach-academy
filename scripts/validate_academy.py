#!/usr/bin/env python3
"""Static release checks for Hybrid Coach Academy. No third-party packages required."""
from __future__ import annotations
import json, pathlib, re, subprocess, sys, tempfile
from html.parser import HTMLParser

ROOT = pathlib.Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
CONTENT = ROOT / "content"
errors: list[str] = []

class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.details_open = 0
        self.details_close = 0
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.append(values["id"])
        if tag == "details":
            self.details_open += 1
    def handle_endtag(self, tag):
        if tag == "details":
            self.details_close += 1

if not INDEX.exists():
    errors.append("index.html is missing")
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
if "function resumeLesson()" not in html or 'onclick="resumeLesson()"' not in html:
    errors.append("Home resume action is not wired to resumeLesson()")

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
    seen = set()
    for unit in units:
        unit_id = unit.get("id", "")
        if not unit_id or unit_id in seen:
            errors.append(f"{filename}: missing or duplicate unit id {unit_id!r}")
        seen.add(unit_id)
        for field in ("title", "objectives", "prerequisites", "sections", "coach", "case", "evidence", "questions"):
            if not unit.get(field):
                errors.append(f"{filename}/{unit_id}: missing {field}")
        deep_dive = unit.get("deepDive")
        if not isinstance(deep_dive, list) or not deep_dive:
            errors.append(f"{filename}/{unit_id}: missing deepDive teaching slide")
        else:
            for slide in deep_dive:
                if not slide.get("title") or not slide.get("body") or not slide.get("application"):
                    errors.append(f"{filename}/{unit_id}: incomplete deepDive slide")
        references = unit.get("references")
        if not isinstance(references, list) or not references:
            errors.append(f"{filename}/{unit_id}: missing learning references")
        else:
            for reference in references:
                if not reference.get("title") or not reference.get("kind") or not reference.get("note"):
                    errors.append(f"{filename}/{unit_id}: incomplete reference entry")
                if not str(reference.get("url", "")).startswith("https://"):
                    errors.append(f"{filename}/{unit_id}: reference URL must use HTTPS")
        question_ids = set()
        for question in unit.get("questions", []):
            question_id = question.get("id", "")
            if not question_id or question_id in question_ids:
                errors.append(f"{filename}/{unit_id}: missing or duplicate question id {question_id!r}")
            question_ids.add(question_id)
            if not question.get("q") or not isinstance(question.get("a"), list) or len(question["a"]) < 3:
                errors.append(f"{filename}/{unit_id}: malformed question {question.get('id')}")
                continue
            answer = question.get("c")
            if not isinstance(answer, int) or answer < 0 or answer >= len(question["a"]):
                errors.append(f"{filename}/{unit_id}: invalid answer index for {question.get('id')}")
            if not question.get("e"):
                errors.append(f"{filename}/{unit_id}: missing explanation for {question.get('id')}")

profile_start = html.find("const anatomyProfiles=[")
profile_end = html.find("function renderAnatomyProfile", profile_start)
if profile_start < 0 or profile_end < 0:
    errors.append("Curated anatomy profile registry is missing")
else:
    profile_region = html[profile_start:profile_end]
    profile_names = re.findall(r"""(?:\"name\"|name)\s*:\s*[\"']([^\"']+)[\"']""", profile_region)
    profile_count = len(set(profile_names))
    if profile_count < 67:
        errors.append(f"Expected at least 67 unique curated anatomy profiles, found {profile_count}")
    if "seenProfileNames" not in profile_region:
        errors.append("Anatomy profile registry must deduplicate repeated names")

catalog_path = CONTENT / "anatomy-structures.json"
if not catalog_path.exists():
    errors.append("Missing 634-structure anatomy catalog")
else:
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
        if len(catalog) != 634:
            errors.append(f"Anatomy catalog should contain 634 structures, found {len(catalog)}")
        names = [x.get("name") for x in catalog]
        if len(names) != len(set(names)):
            errors.append("Anatomy catalog contains duplicate structure names")
        for item in catalog:
            for field in ("name", "layer", "side", "source"):
                if not item.get(field):
                    errors.append(f"Anatomy catalog entry missing {field}: {item.get('name')}")
                    break
    except Exception as exc:
        errors.append(f"Invalid anatomy structure catalog: {exc}")

if 'class="anatomy-workspace"' not in html or 'class="anatomy-stage-dock"' not in html or 'class="anatomy-console"' not in html:
    errors.append("Anatomy Lab must use the persistent 3D workspace and independent information console")
if 'id="anatomy-stage"' not in html or html.count('id="anatomy-stage"') != 1:
    errors.append("Anatomy Lab must contain exactly one interactive 3D stage")
if 'id="home-anatomy-preview"' in html or '<model-viewer' in html:
    errors.append("Home and anatomy lab must reuse the single shared 3D scene, not load a second model viewer")
if 'function placeAnatomyStage(destination)' not in html or "placeAnatomyStage('home')" not in html:
    errors.append("The shared anatomy scene must move between the home preview and anatomy lab")
if "systems-core.json" not in html:
    errors.append("Human body systems course is not connected to the academy UI")

# Release guardrails for the unified anatomy/motion workspace and interface.
if "const inferredSide=metadataSide" not in html or "dx<0?'left':'right'" not in html or "Math.abs(dx)<size.x*.025" not in html:
    errors.append("Kinematic rig must infer left/right limb sides when GLB metadata is absent")
if "movementDemoButton.setAttribute('aria-pressed','true')" not in html or "movementDemoButton.setAttribute('aria-pressed','false')" not in html:
    errors.append("Movement playback must expose a consistent pressed/running state")
if "scrubControl.disabled=!rigReady" not in html:
    errors.append("Movement scrubber must be disabled when the 3D rig is unavailable")
if "focused anatomy lab redesign" not in html or "Product-wide visual system" not in html:
    errors.append("The academy-wide visual refresh is missing")
if "const advancedTable=renderRows(rows.slice(7,14)" not in html or "class=\"biomech-deep\"" not in html:
    errors.append("Advanced biomechanics must be progressively disclosed instead of cluttering every movement view")
if 'data-table-reveal aria-expanded="false"><span hidden>' not in html:
    errors.append("Movement analysis should support active recall with answers hidden by default")
if "if(status)status.textContent=rigMessage;  if(status)status.textContent=rigMessage;" in html:
    errors.append("Duplicate anatomy status assignment remains")
if "state.lastPage=lessonSlideIndex" not in html or "Number(state.lastPage)" not in html:
    errors.append("The lesson reader must persist and restore its last page")
if "correct-answer" not in html or "btns.forEach((button,index)" not in html:
    errors.append("Quiz answers must lock after selection and reveal the correct choice")
if "answerOrder=q.a.map" not in html or "answerOrder[i]===q.c" not in html:
    errors.append("Quiz answer choices must be shuffled without corrupting the answer key")
if "mesh.userData?.side==='left'" not in html or "mesh.userData?.side==='right'" not in html or "namedBone" not in html or "endpoint(humerus,true)" not in html:
    errors.append("Kinematic rig must anchor joints to named anatomical bone geometry and side metadata")
if "const isSkeleton=mesh.userData?.layer==='skeleton'" not in html or "return isSkeleton&&" not in html or "arm&&isSkeleton" not in html or "leg&&isSkeleton" not in html:
    errors.append("Named bone pivot matching must exclude muscle meshes")
if any(token not in html for token in ("const armMuscles=", "const forearmMuscles=", "const hipMuscles=", "const calfMuscles=", "const trunkStructures=", "else if(trunkStructures.test(name))target=trunkPivot")):
    errors.append("Named muscle groups must be assigned to their appropriate limb or trunk segments")
if "CC BY-SA 4.0" not in html or "BodyParts3D" not in html or "Z-Anatomy" not in html:
    errors.append("Anatomy model attribution and license notice are missing")

if html.count('id="anatomy-stage"') != 1:
    errors.append("Anatomy Lab must contain exactly one persistent 3D stage")
if "function setAnatomyMode(mode)" not in html or 'data-anatomy-mode="structure"' not in html or 'data-anatomy-mode="motion"' not in html:
    errors.append("Anatomy Lab structure/motion modes are not fully wired")
if 'id="movement-demo-play"' not in html or 'id="movement-demo-scrub"' not in html:
    errors.append("Interactive movement demonstration controls are missing")
if 'id="motion-visual"' in html or 'id="motion-svg-' in html:
    errors.append("A duplicate 2D mannequin must not be shown beside the shared 3D anatomy model")
if 'מעבדה אנטומית 3D' not in html or 'id="anatomy-stage"' not in html:
    errors.append("Anatomy Lab must present the shared 3D atlas as its primary workspace")
if 'id="exercise-analyze"' not in html or "showExerciseAnalysis();" not in html or "document.getElementById('exercise-analyze')?.addEventListener" not in html:
    errors.append("Exercise analysis must initialize automatically and have a working analyze action")
if 'onclick="anatomyIsolateSelected()"' not in html or 'onclick="anatomyShowAll()"' not in html:
    errors.append("The anatomy atlas must support isolating a selected structure and restoring the layer view")
if 'data-anatomy-mode="exercise"' not in html or 'id="anatomy-exercise-panel"' not in html:
    errors.append("Exercise analysis must be available as a separate first-level anatomy lab mode")
if '<details class="lab-advanced exercise-advanced">' in html:
    errors.append("Exercise analysis must be visible without opening a hidden disclosure panel")
if 'transform-origin:center' in html:
    errors.append("Global SVG transform origin overrides joint pivots and breaks articulated movement")
if 'window.anatomyMotionModuleReady=true' not in html or 'Independent fallbacks: learning tools remain usable' not in html:
    errors.append("Movement lab must remain operational when WebGL or the 3D CDN fails")
if 'anatomySearchModuleReady=true' not in html or "catalogPromise ||= fetch('./content/anatomy-structures.json')" not in html:
    errors.append("Anatomy structure search must remain available without the 3D engine")
if 'moved>7' not in html:
    errors.append("Anatomy selection must distinguish a tap from a drag gesture")
if 'data-learning-choice' not in html or 'scheduleReview(\'unit:\'+currentUnit.id' not in html:
    errors.append("Lessons must include an active-recall check connected to spaced review")
if "anatomy-stage-dock" not in html or "position:sticky" not in html:
    errors.append("Persistent anatomy stage layout is missing")

# Syntax-check every inline script with the Node version on the GitHub runner.
scripts = re.findall(r"<script\b([^>]*)>([\s\S]*?)</script\s*>", html, flags=re.I)
checked = 0
for attrs, source in scripts:
    if re.search(r"\bsrc\s*=", attrs, flags=re.I) or re.search(r"""\btype\s*=\s*["']importmap["']""", attrs, flags=re.I) or not source.strip():
        continue
    is_module = re.search(r"""type\s*=\s*["']module["']""", attrs, flags=re.I)
    suffix = ".mjs" if is_module else ".js"
    with tempfile.NamedTemporaryFile("w", suffix=suffix, encoding="utf-8", delete=False) as handle:
        handle.write(source)
        temp_path = pathlib.Path(handle.name)
    result = subprocess.run(["node", "--check", str(temp_path)], text=True, capture_output=True)
    temp_path.unlink(missing_ok=True)
    checked += 1
    if result.returncode:
        errors.append(f"Inline {'module' if is_module else 'classic'} script syntax error:\n{result.stderr.strip()}")


# Movement analysis must have a profile and an animation mapping for every selectable motion.
movement_select = re.search(r'<select[^>]*id="movement-select"[^>]*>([\s\S]*?)</select>', html)
movement_ids = set(re.findall(r'<option[^>]*value="([^"]+)"', movement_select.group(1))) if movement_select else set()
data_start = html.find("const movementData={")
data_end = html.find("function showMovementAnalysis", data_start)
if data_start < 0 or data_end < 0:
    errors.append("Movement analysis data registry is missing")
else:
    data_region = html[data_start:data_end]
    profile_ids = set(re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*):\s*\{", data_region, flags=re.M))
    profile_ids.update(re.findall(r'"([A-Za-z][A-Za-z0-9]*)":\s*\{', data_region))
    missing_profiles = sorted(movement_ids - profile_ids)
    if missing_profiles:
        errors.append("Movement analysis profiles missing: " + ", ".join(missing_profiles))
demo_start = html.find("const movementDemoMap={")
demo_end = html.find("let movementDemoFrame", demo_start)
if demo_start < 0 or demo_end < 0:
    errors.append("Movement demonstration map is missing")
else:
    demo_region = html[demo_start:demo_end]
    demo_ids = set(re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*):\s*\{", demo_region, flags=re.M))
    missing_demos = sorted(movement_ids - demo_ids)
    if missing_demos:
        errors.append("Movement demonstrations missing: " + ", ".join(missing_demos))

# Every exercise selector entry must have a complete analysis and anatomy/movement links.
exercise_select = re.search(r'<select[^>]*id="exercise-select"[^>]*>([\s\S]*?)</select>', html)
exercise_ids = set(re.findall(r'<option[^>]*value="([^"]+)"', exercise_select.group(1))) if exercise_select else set()
exercise_start = html.find("const exerciseData={")
exercise_end = html.find("function showExerciseAnalysis", exercise_start)
if exercise_start < 0 or exercise_end < 0:
    errors.append("Exercise biomechanics data registry is missing")
else:
    exercise_region = html[exercise_start:exercise_end]
    exercise_profile_ids = set(re.findall(r"^\s*([A-Za-z][A-Za-z0-9]*):\s*\{", exercise_region, flags=re.M))
    exercise_profile_ids.update(re.findall(r'"([A-Za-z][A-Za-z0-9]*)":\s*\{', exercise_region))
    missing_exercises = sorted(exercise_ids - exercise_profile_ids)
    if missing_exercises:
        errors.append("Exercise analysis profiles missing: " + ", ".join(missing_exercises))
    related_start = html.find("const related={", exercise_end)
    related_end = html.find("}[id];", related_start)
    if related_start < 0 or related_end < 0:
        errors.append("Exercise-to-anatomy and movement links are missing")
    else:
        related_region = html[related_start:related_end]
        related_ids = set(re.findall(r"([A-Za-z][A-Za-z0-9]*):\s*\{moves:", related_region))
        if exercise_ids - related_ids:
            errors.append("Exercise links missing for: " + ", ".join(sorted(exercise_ids - related_ids)))
        movement_names_start = html.find("const movementNames={", related_end)
        movement_names_end = html.find("const moveButtons", movement_names_start)
        movement_names_region = html[movement_names_start:movement_names_end]
        movement_label_ids = set(re.findall(r"([A-Za-z][A-Za-z0-9]*):", movement_names_region))
        linked_moves = set()
        for move_list in re.findall(r"moves:\[([^\]]+)\]", related_region):
            linked_moves.update(re.findall(r"'([A-Za-z][A-Za-z0-9]*)'", move_list))
        if linked_moves - movement_label_ids:
            errors.append("Exercise movement labels missing: " + ", ".join(sorted(linked_moves - movement_label_ids)))
        anatomy_start = html.find("const anatomyProfiles=[")
        anatomy_end = html.find("function renderAnatomyProfile", anatomy_start)
        anatomy_region = html[anatomy_start:anatomy_end]
        anatomy_names = set(re.findall(r"""(?:["']name["']|name)\s*:\s*["']([^"']+)["']""", anatomy_region))
        linked_muscles = set()
        for muscle_list in re.findall(r"muscles:\[([^\]]+)\]", related_region):
            linked_muscles.update(re.findall(r"'([^']+)'", muscle_list))
        if linked_muscles - anatomy_names:
            errors.append("Exercise muscle profile links missing: " + ", ".join(sorted(linked_muscles - anatomy_names)))

if "visualCards(x[1])" in html:
    errors.append("Learning reader still injects generated blue visual cards")
if "window.setAnatomyMode?.('motion')" not in html or "window.setAnatomyMode?.('structure')" not in html:
    errors.append("Anatomy cross-links must switch to the panel they open")
if "lessonLoadToken" not in html or "requestToken!==lessonLoadToken" not in html:
    errors.append("Lesson navigation must ignore stale asynchronous content loads")
if "reader-print-document" not in html or "reader-print-page" not in html:
    errors.append("Complete chapter print/PDF view is missing")
if ".anatomy-console{height:auto!important" not in html or "overflow:visible!important" not in html:
    errors.append("Mobile anatomy console must use natural page scrolling")

if 'aria-label="ניווט ראשי"' not in html or "show('study')" not in html or "show('exam')" not in html or "show('anatomy')" not in html:
    errors.append("The three primary learning modes must remain directly accessible from the header")
if "course-progress-caption" not in html or "course-completion" not in html:
    errors.append("Curriculum list must display per-course completion progress")
if 'id="quiz-progress-fill"' not in html or "function retryCurrentQuiz()" not in html or "quiz-result-actions" not in html:
    errors.append("Quiz sessions must show progress and actionable end-of-test results")

if '<details class="reader-sidebar"' not in html or "window.matchMedia('(min-width: 901px)')" not in html:
    errors.append("Lesson reader must keep its contents collapsible on mobile and open on desktop")
if "if(play){play.disabled=true;play.textContent='הנפשה לא זמינה'}" not in html or "if(scrub)scrub.disabled=true" not in html:
    errors.append("Fallback mode must disable motion controls when no 3D rig is active")
if "הניתוח מציג את פעולת המפרקים והשרירים לפי הידע המקצועי" not in html:
    errors.append("Fallback motion panel must explain its non-animated analytical mode honestly")
if "#anatomy .anatomy-stage-dock{height:auto!important;min-height:0!important;max-height:none!important" not in html:
    errors.append("Mobile anatomy stage must not inherit a fixed-height dock that clips the model")

if errors:
    print("ACADEMY VALIDATION FAILED")
    for error in errors:
        print(" - " + error)
    sys.exit(1)

unit_count = 0
question_count = 0
for filename in course_files.values():
    data = json.loads((CONTENT / filename).read_text(encoding="utf-8"))
    unit_count += len(data["units"])
    question_count += sum(len(u["questions"]) for u in data["units"])
if unit_count < 110:
    errors.append(f"Expected at least 110 authored learning units, found {unit_count}")
if question_count < 376:
    errors.append(f"Expected at least 376 retrieval questions, found {question_count}")
summary_match = re.search(r'<b>(\d+)</b> שאלות תרגול', html)
if summary_match and int(summary_match.group(1)) != question_count:
    errors.append(f"Curriculum question count says {summary_match.group(1)}, but content contains {question_count}")
if errors:
    print("ACADEMY VALIDATION FAILED")
    for error in errors:
        print(" - " + error)
    sys.exit(1)
print(f"ACADEMY VALIDATION PASSED — {len(course_files)} courses, {unit_count} units, {question_count} questions, {checked} inline scripts.")
