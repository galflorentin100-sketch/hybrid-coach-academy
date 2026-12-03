# Implementation status and release truth

This branch is a first product foundation, not a completed professional academy. It establishes the two-mode navigation, mobile-first visual direction, a small working lesson/exam flow, local progress, and an explicit anatomy-lab integration contract.

## Working now
- Two primary entry points: Study and Exam.
- Course outline navigation.
- One authored sample learning unit on energy systems.
- Small demonstration question bank with answer explanations.
- Local progress and a basic error review list.
- Hebrew RTL responsive styling.

## Not yet complete
- The curriculum outline is not equivalent to complete authored course content.
- The current quiz bank is a demonstration set, not an exam-grade question bank.
- Spaced repetition is a basic prototype and requires a robust tested algorithm.
- Anatomy lab does not yet contain the required realistic licensed 3D human model.
- No authenticated backend, coach workspace, trainee app, nutrition planner, or production-grade program builder is included yet.
- No professional certification is awarded.

## Immediate engineering work
1. Split monolithic page into app shell, curriculum data, lesson renderer, exam engine and progress service.
2. Author and scientifically review every curriculum unit, starting with material the user supplied for exercise physiology.
3. Integrate a licensed anatomy GLB/GLTF asset with region metadata and touch interactions.
4. Replace demo quizzes with validated question banks and case-based assessment.
5. Implement mastery tracking and spaced retrieval with automated tests.
6. Add backend/auth only when multi-user data and coach-trainee workflows are ready.
