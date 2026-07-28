# RollCall - Face Recognition Attendance System

Group project for the Department of CSE. RollCall registers each student
with 3 face photos (front, left, right) and then marks attendance from a
live camera feed. One scan per student per day, enforced by the database.

Built with Python, OpenCV (YuNet + SFace models), SQLite and CustomTkinter.
Works fully offline after a one-time model download. No cloud services,
no fees, all data stays on the machine.

## Features

- Guided registration: the app watches your head position and captures
  the front/left/right photos automatically as you turn your head
- Duplicate protection: same ID is blocked, and if the same face is
  already registered under a different ID you get a warning
- Live attendance with name + match score drawn on the video
- One mark per student per day (UNIQUE index in the database, so a
  second scan the same day cannot create a duplicate row)
- Attendance timings: opens / late-after / closes, editable from the
  sidebar and stored in the database. Scans after the late time are
  marked Late, scans outside the window are refused
- Manual override: teacher can mark an absent student Present (or
  remove a wrong mark) from the Edit Details dialog
- Dashboard with Present/Late/Absent counts and a 7-day chart
- Records page with date/department/year/search filters and CSV export
- Students page: view photos, edit details (ID changes carry photos,
  face data and attendance history along), delete cleanly
- Voice greeting on successful scan (can be turned off in config.py)

## How to run

You need Python 3.10 or newer (python.org, tick "Add python.exe to PATH"
during install).

Easiest way on Windows: double-click run_app.bat. It creates a virtual
environment, installs the packages and starts the app.

Manual way:

    cd face-attendance-system
    python -m venv .venv
    .venv\Scripts\activate          (Linux/mac: source .venv/bin/activate)
    pip install -r requirements.txt
    python main.py

The first launch downloads two model files (about 40 MB) and shows a
progress bar. After that the app works without internet.

## Building the standalone app

Double-click build_exe.bat. You get dist\RollCall.exe, a single file
that runs on any Windows PC without Python installed. It creates its
data\ and models\ folders next to itself.

We develop in VS Code and hand over the exe for demos, same codebase.

## How the face recognition works

1. YuNet (OpenCV model zoo) finds faces in each frame, giving a box and
   5 landmarks: eyes, nose tip, mouth corners.
2. SFace aligns the face using the landmarks and turns it into a vector
   of 128 numbers, called an embedding. Think of it as a face fingerprint.
3. Matching is cosine similarity between the live embedding and every
   stored one. Above the 0.36 threshold (the value recommended by
   OpenCV) it counts as the same person.
4. Why 3 photos per student? Front + left + right embeddings cover more
   head angles, so recognition works while people walk past naturally.
5. A student is only marked after 7 confident hits within the last 12
   frames. This stops flicker and one-frame false matches.

Questions we prepared for (viva):

- Why not compare photos directly? Comparing embeddings is much faster
  and more robust than pixel comparison. The photos are only kept so a
  human can verify who is registered.
- What about twins or look-alikes? Raise RECOG_THRESHOLD in config.py
  (e.g. 0.40). Registration also warns when a new face matches an
  existing student.
- Why SQLite and not MySQL? Single machine, zero setup, ACID compliant,
  ships with Python. All SQL sits in app/core/database.py so swapping
  to MySQL later means changing one file.
- Accuracy? SFace reports 99.6% on the LFW benchmark. YuNet is built
  for real-time use on normal CPUs.
- Privacy? Embeddings are one-way, the face cannot be reconstructed
  from them. Deleting a student removes photos, embeddings and history.

## Project layout

    face-attendance-system/
      main.py               entry point, first-run model download
      config.py             all settings in one place
      run_app.bat           one-click run (Windows)
      build_exe.bat         build the standalone exe
      app/
        core/
          database.py       SQLite: students, embeddings, attendance, settings
          face_engine.py    detection + embeddings + matching
          camera.py         threaded webcam reader
          speaker.py        offline voice feedback
        ui/
          main_window.py    sidebar shell, timings dialog
          theme.py          fonts, colours, face-box drawing
          widgets.py        shared widgets
          pages/            dashboard, register, attendance, records, students
      tests/                unit tests: python -m pytest tests/ -v
      models/               downloaded model files
      data/                 attendance.db and photos/<student_id>/

## Common problems

- Camera black or not found: close Zoom/Teams, check Windows camera
  privacy settings, or set CAMERA_INDEX = 1 in config.py
- Model download fails: check internet and restart, it only downloads once
- Registered student shows "Unknown": better lighting, or re-register,
  or lower RECOG_THRESHOLD to 0.32
- Wrong person matched: raise RECOG_THRESHOLD to 0.40
- Laggy preview: set FRAME_WIDTH/HEIGHT to 640x480 in config.py

Team members and college name go in config.py (shown in the About dialog).
