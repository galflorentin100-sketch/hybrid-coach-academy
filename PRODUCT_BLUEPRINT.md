# Hybrid Coach Academy — Product Blueprint

## Product promise
A rigorous, Hebrew-first professional learning system for developing a high-level hybrid coach. The learner should never feel lost: the academy exposes exactly three top-level modes: **Study**, **Exam**, and **Anatomy Lab**. Navigation inside either mode is linear and contextual. Do not add dashboards full of shortcuts, tool grids, or a separate button for every feature.

## Product boundaries
- Product 1: Hybrid Coach Academy (first build).
- Product 2: Hybrid Coach (coach workspace: clients, assessment, programming, nutrition guidance within scope, recovery, communication).
- Product 3: Hybrid Beast (trainee companion: adherence, daily plan, education, progress, coach communication).
- Products 2 and 3 share athlete profiles, plans, session completion, subjective feedback, progress metrics, and coach notes through a permissioned backend.
- Keep this repository dedicated to the academy until its first release. The other products are future modules, not fake menu items in the academy.

## UX rules
1. Exactly three primary modes: Study, Exam, and Anatomy Lab. Do not add more top-level modes.
2. Resume the last lesson automatically.
3. One clear next action on each screen.
4. Breadcrumb/back navigation; no maze of nested menus.
5. Content first; controls appear only when relevant.
6. Mobile-first, accessible contrast, keyboard support, reduced-motion support.
7. Never advertise a lesson, model, feature, or certification that is not actually implemented.
8. Progress means demonstrated learning, not merely opening a page.

## Learning architecture
Every learning unit must contain:
- measurable learning objectives;
- prerequisites;
- precise definitions and conceptual explanation;
- mechanisms and causal relationships;
- figures/animations or interactive visualizations where useful;
- practical coaching implications;
- worked examples and common misconceptions;
- retrieval questions with explanations;
- application case;
- source list and evidence classification;
- review schedule and mastery criteria.

Mastery states: unseen → learning → practicing → proficient → mastered. Marking a lesson read is not mastery. Use retrieval practice and spaced repetition; wrong answers return sooner, correct answers gradually lengthen intervals. Store attempts, confidence, response time, and error categories. User can always review due items from within Exam mode.

## Curriculum map
### A. Human body and movement sciences
1. Cell biology, tissue structure, membrane transport, homeostasis and feedback.
2. Skeletal anatomy: bones, landmarks, joints, joint structure and movement.
3. Muscle anatomy: architecture, origins, insertions, innervation, actions, force-length and force-velocity.
4. Functional anatomy: agonists, antagonists, synergists, stabilizers, kinetic chains.
5. Kinesiology: planes, axes, joint actions, gait, posture, movement analysis.
6. Biomechanics: Newtonian mechanics, vectors, torque, levers, center of mass, ground reaction force, impulse, power, stiffness and stability.
7. Exercise physiology: ATP turnover, phosphagen system, glycolysis, oxidative metabolism, lactate, oxygen uptake, VO2max, thresholds, EPOC, fatigue, thermoregulation.
8. Cardiovascular, respiratory, nervous, endocrine, renal, digestive and immune systems in exercise.
9. Growth, maturation, aging, sex-related physiological considerations, and individual variability.

### B. Training science
1. Adaptation, specificity, overload, progression, reversibility, variation and individualization.
2. Resistance training: strength, hypertrophy, power, muscular endurance, exercise selection, technique, volume, intensity, frequency, proximity to failure.
3. Endurance training: aerobic base, threshold, VO2max, economy, interval methods, continuous methods, distribution of intensity.
4. Speed, acceleration, maximum velocity, agility, change of direction, reaction and coordination.
5. Plyometrics, stretch-shortening cycle, landing mechanics and elastic qualities.
6. Mobility, flexibility, motor control and warm-up.
7. Concurrent training and interference management.
8. Load monitoring: internal/external load, RPE, session-RPE, heart rate, HRV limitations, wellness, acute/chronic context.
9. Periodization: micro/meso/macrocycles, tapering, peaking, deloads and competition planning.

### C. Hybrid and sport specializations
1. Hybrid performance: concurrent demands, weekly architecture, strength-endurance tradeoffs, fatigue management.
2. HYROX: event demands, station technique, running under fatigue, pacing, transitions, training plans.
3. CrossFit: weightlifting, gymnastics, monostructural work, mixed-modal programming, scaling and safety.
4. Running: 5K through marathon, technique, economy, testing, race preparation.
5. Triathlon: swim/bike/run, transitions, discipline-specific programming and event preparation.
6. OCR/Ninja: grip, obstacle technique, climbing, carries, grip endurance, course strategy.
7. Functional fitness and field conditioning.
8. Combat-sport physical preparation: strength, power, repeat-effort ability, conditioning and safe scope boundaries.

### D. Coaching practice
1. Intake, goal setting, readiness and scope of practice.
2. Screening and referral boundaries; no diagnosis.
3. Fitness testing: validity, reliability, protocols, interpretation and retesting.
4. Program design from needs analysis through progression.
5. Exercise instruction, cueing, feedback and technique correction.
6. Individual and group coaching; communication and behavior change.
7. Program adjustment based on adherence, recovery, performance and life constraints.
8. Case studies and supervised practical experience.

### E. Nutrition, recovery and health
1. Energy balance, body composition and measurement limitations.
2. Macronutrients, micronutrients, fiber and hydration.
3. Sports nutrition around strength, endurance and hybrid training.
4. Protein distribution, carbohydrate availability and fueling.
5. Sleep, recovery, stress, fatigue and load management.
6. Injury risk reduction, return-to-training principles and referral.
7. Scope: coaches educate within credentials; individualized medical nutrition therapy and diagnosis are referred to licensed professionals.

### F. Research literacy
1. Research questions, study designs, bias and confounding.
2. Evidence hierarchy, systematic reviews and guidelines.
3. Statistics: uncertainty, confidence intervals, effect sizes and practical significance.
4. Critical appraisal and reproducibility.
5. Translating evidence into coaching decisions; separating evidence, consensus, hypothesis and opinion.

## Anatomy 3D requirements
The anatomy lab is a core requirement, not a decorative hero image. It must use a licensed, anatomically meaningful 3D human asset (GLB/GLTF or equivalent) with documented provenance and license. Required interactions: orbit/360 rotation, zoom, reset view, front/back/side views, selectable mesh regions, labels, layer visibility (skin, superficial muscles, deep muscles, skeleton), search by structure, and a linked information panel (origin, insertion, innervation, action, role in movement, exercise examples). On touch devices support drag rotation and pinch zoom. Do not substitute a silhouette, SVG, static image, or generic mannequin while claiming it is a real anatomy model. If the licensed model asset is not integrated, label the lab as not yet complete.

## Assessment and memory
- Question types: single best answer, multiple select, ordering, image identification, movement analysis, case-based programming.
- Explanations must teach why the correct answer is correct and why distractors are wrong.
- Track errors by concept (not only by question ID).
- Spaced repetition intervals should be tested; wrong answers reset/shorten intervals, correct answers lengthen them progressively.
- Exams should include a blueprint by topic and difficulty; do not claim mastery based on a tiny quiz bank.
- Content versioning and answer-key review are mandatory.

## Future products
### Hybrid Coach (coach app)
Client roster, profiles, consent and permissions, goals, intake, assessments, exercise library, session builder, strength/endurance/hybrid program builder, periodization, nutrition education/planning within professional scope, recovery monitoring, coach review/approval, messaging, reports and audit history.

### Hybrid Beast (trainee app)
Simple daily action plan; adherence and habit support; adaptive training calendar; exercise demonstrations; plain-language education; session logging; RPE/readiness/sleep feedback; progress and milestones; safe missed-session recovery; coach messaging and plan updates. It must not shame users for missed sessions or encourage unsafe training.

### Shared platform
Role-based access, explicit client-coach relationship, consent, least-privilege data access, audit logs, export/delete workflows, secure authentication, backups, and privacy-by-design. Sensitive health data requires heightened safeguards and applicable legal review before launch.

## Technical target
- Mobile-first web app/PWA for academy; reliable iOS Safari support.
- Split content, UI, assessment engine, and progress logic into maintainable modules rather than one giant HTML file.
- Use a real database and authenticated backend before multi-user products; local storage is prototype-only.
- Tests for navigation, progress persistence, quiz scoring, spaced repetition, access controls and responsive behavior.
- Content schema should support Hebrew RTL, citations, media, learning objectives, questions, prerequisites, and revisions.
- Do not ship placeholder lessons as complete. Each unit must pass editorial and scientific review.

## Release gates
1. Content inventory and source mapping complete.
2. Core curriculum authored to agreed depth.
3. Assessment bank reviewed and balanced.
4. Memory/review engine validated.
5. Licensed 3D anatomy model integrated and tested on iPhone.
6. Accessibility, responsive and browser tests pass.
7. Coach/trainee products remain out of academy UI until implemented.
