"""
RollCall - central configuration.

Every setting a teammate (or examiner) might want to change lives here:
college identity, camera index, AI thresholds, attendance rules, file paths.
"""

import sys
from pathlib import Path

# ---------------------------------------------------------------- identity
APP_NAME = "RollCall"
APP_TAGLINE = "Face Recognition Attendance System"
APP_VERSION = "1.0.0"

COLLEGE_NAME = "Your College Name"            # <-- put your college here
DEPARTMENT_NAME = "Department of CSE"
TEAM_MEMBERS = [                              # <-- shown in the About dialog
    "Member 1 (Roll No)",
    "Member 2 (Roll No)",
    "Member 3 (Roll No)",
]
PROJECT_GUIDE = "Prof. Guide Name"

# ---------------------------------------------------------------- paths
# When packaged as an .exe (PyInstaller), keep data/ and models/ NEXT TO the
# exe so the database survives updates and models download only once.
if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
PHOTOS_DIR = DATA_DIR / "photos"
DB_PATH = DATA_DIR / "attendance.db"


def ensure_dirs() -> None:
    for d in (DATA_DIR, MODELS_DIR, PHOTOS_DIR):
        d.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------- AI models
# Official OpenCV Zoo models (small, fast, fully offline after first download):
#   YuNet -> face detection (box + 5 facial landmarks)
#   SFace -> face recognition (a 128-number "face fingerprint" per face)
DETECTOR_FILE = "face_detection_yunet_2023mar.onnx"
RECOGNIZER_FILE = "face_recognition_sface_2021dec.onnx"

# The models live in the opencv_zoo repo under Git LFS, so we must use
# media.githubusercontent.com (real bytes), NOT github raw (LFS pointer).
# Several mirrors are tried in order until one succeeds.
MODEL_URLS = {
    DETECTOR_FILE: [
        "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/"
        "models/face_detection_yunet/face_detection_yunet_2023mar.onnx",
        "https://github.com/opencv/opencv_zoo/raw/main/models/"
        "face_detection_yunet/face_detection_yunet_2023mar.onnx",
        "https://huggingface.co/opencv/face_detection_yunet/resolve/main/"
        "face_detection_yunet_2023mar.onnx",
    ],
    RECOGNIZER_FILE: [
        "https://media.githubusercontent.com/media/opencv/opencv_zoo/main/"
        "models/face_recognition_sface/face_recognition_sface_2021dec.onnx",
        "https://github.com/opencv/opencv_zoo/raw/main/models/"
        "face_recognition_sface/face_recognition_sface_2021dec.onnx",
        "https://huggingface.co/opencv/face_recognition_sface/resolve/main/"
        "face_recognition_sface_2021dec.onnx",
    ],
}
# sanity floor (bytes) so a failed/HTML download is rejected
MODEL_MIN_BYTES = {DETECTOR_FILE: 100_000, RECOGNIZER_FILE: 20_000_000}

# ---------------------------------------------------------------- camera
CAMERA_INDEX = 0            # 0 = built-in webcam; try 1 for an external USB cam
CAMERA_FALLBACKS = [0, 1, 2]
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720
MIRROR_PREVIEW = True       # selfie-style preview (keep True — used consistently
                            # for BOTH registration and recognition)

# ---------------------------------------------------------------- recognition
DETECT_SCORE_THRESHOLD = 0.65   # YuNet minimum face confidence
                                # (kept moderate so turned heads still detect)
RECOG_THRESHOLD = 0.36          # SFace cosine similarity >= this  => same person
                                # (0.363 is the official OpenCV Zoo value)
MIN_FACE_WIDTH_FRAC = 0.10      # ignore tiny/far faces (<10% of frame width)

# Anti-flicker: a student is marked only after being recognised in
# STABLE_HITS of the last STABLE_WINDOW frames.
STABLE_WINDOW = 12
STABLE_HITS = 7
REHIT_COOLDOWN_SEC = 12         # seconds before the same face can trigger again

# ---------------------------------------------------------------- registration
POSES = ("front", "left", "right")   # the 3 stored photos
REGISTER_FRONT_RATIO = 0.12     # |yaw| below this -> looking straight
# Side photos are ADAPTIVE: after the front photo we remember the nose
# position, and a small turn AWAY from that baseline (in any order:
# left-then-right or right-then-left) triggers the capture.
REGISTER_SIDE_DELTA = 0.08      # how much the nose must move from the
                                # front baseline (small = easy to trigger)
REGISTER_HOLD_FRAMES = 6        # frames to hold a pose before auto-capture
DUPLICATE_FACE_THRESHOLD = 0.42 # warn if a "new" face matches an existing student

STUDENT_ID_PATTERN = r"^[A-Za-z0-9_-]{2,32}$"
DEPARTMENTS = ["CSE", "IT", "AIML", "ECE", "EEE", "MECH", "CIVIL"]
YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year"]

# ---------------------------------------------------------------- attendance rules
# DEFAULT timings — the LIVE values are edited inside the app itself
# (sidebar -> Attendance Timings -> Edit) and stored in the database, so no
# code change is ever needed to adjust them.
ATTENDANCE_START = "00:00"      # marking allowed from this time
LATE_AFTER = "09:15"            # entries after this are marked LATE
ATTENDANCE_END = "23:59"        # marking closes after this time
VOICE_FEEDBACK = True           # spoken "Welcome, <name>" (needs pyttsx3)

# ---------------------------------------------------------------- UI colours
ACCENT = "#2563eb"              # blue
ACCENT_HOVER = "#1d4ed8"
SUCCESS = "#16a34a"
WARNING = "#d97706"
DANGER = "#dc2626"
INFO = "#0891b2"
