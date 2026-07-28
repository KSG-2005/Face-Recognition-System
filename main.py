"""
RollCall - entry point.

First run: shows a small window that downloads the two AI model files
(about 40 MB, one time only). Every later run starts instantly and
works fully offline.

Run with:   python main.py     (or double-click run_app.bat)
"""

from __future__ import annotations

import threading
import tkinter.messagebox as mb

import customtkinter as ctk

import config
from app.core import face_engine
from app.ui.theme import font, setup_theme


def launch_main_app() -> None:
    from app.ui.main_window import AppWindow   # import late: needs models
    engine = face_engine.FaceEngine()
    app = AppWindow(engine)
    app.mainloop()


def run_downloader_splash() -> bool:
    """Tiny window with a progress bar; returns True when models are ready."""
    setup_theme()
    splash = ctk.CTk()
    splash.title(config.APP_NAME)
    splash.geometry("460x230")
    splash.resizable(False, False)

    ctk.CTkLabel(splash, text=config.APP_NAME, font=font(26, "bold"),
                 text_color=config.ACCENT).pack(pady=(30, 2))
    ctk.CTkLabel(splash, text="First-time setup: downloading AI models "
                 "(about 40 MB)", font=font(12)).pack()
    status = ctk.CTkLabel(splash, text="Connecting...", font=font(11),
                          text_color="gray60")
    status.pack(pady=(10, 4))
    bar = ctk.CTkProgressBar(splash, width=360,
                             progress_color=config.ACCENT)
    bar.set(0)
    bar.pack(pady=6)

    result = {"ok": False, "err": None}

    def progress(fname: str, done: int, total: int) -> None:
        frac = done / total if total else 0
        splash.after(0, lambda: (
            status.configure(text=f"{fname}  {done // 1024} KB"),
            bar.set(frac)))

    def work() -> None:
        try:
            face_engine.download_models(progress)
            result["ok"] = True
        except Exception as exc:            # noqa: BLE001
            result["err"] = str(exc)
        splash.after(0, splash.destroy)

    threading.Thread(target=work, daemon=True).start()
    splash.mainloop()

    if not result["ok"]:
        mb.showerror(
            config.APP_NAME,
            "Could not download the AI models.\n\n"
            f"{result['err']}\n\n"
            "Check your internet connection and start the app again.\n"
            "(This download happens only once.)")
    return result["ok"]


def main() -> None:
    config.ensure_dirs()
    if not face_engine.models_present():
        if not run_downloader_splash():
            return
    launch_main_app()


if __name__ == "__main__":
    main()
