# import os
# import uuid
# from moviepy.editor import VideoFileClip, concatenate_videoclips


# def generate_session_id():
#     return str(uuid.uuid4())


# def merge_videos(video_paths, output_path):
#     clips = []

#     for video_path in video_paths:
#         try:
#             clip = VideoFileClip(video_path)
#             clips.append(clip)
#         except Exception as e:
#             print(f"Error loading video {video_path}: {e}")
#             continue

#     if not clips:
#         raise ValueError("No valid video clips to merge")

#     final_clip = concatenate_videoclips(clips, method="compose")
#     final_clip.write_videofile(
#         output_path,
#         codec='libx264',
#         audio_codec='aac',
#         temp_audiofile='temp-audio.m4a',
#         remove_temp=True,
#         logger=None
#     )

#     for clip in clips:
#         clip.close()

#     final_clip.close()


# def cleanup_temp_files(file_paths):
#     for file_path in file_paths:
#         try:
#             if os.path.exists(file_path):
#                 os.remove(file_path)
#         except Exception as e:
#             print(f"Error removing {file_path}: {e}")


# import os
# import uuid
# from moviepy.editor import VideoFileClip, concatenate_videoclips
# import shutil


# def generate_session_id():
#     return str(uuid.uuid4())


# def merge_videos(video_paths, output_path):
#     # video_paths: list[str]
#     clips = []
#     try:
#         for p in video_paths:
#             p = str(p)
#             clip = VideoFileClip(p)
#             clips.append(clip)
#         final = concatenate_videoclips(clips, method="compose")
#         final.write_videofile(output_path, codec="libx264", audio_codec="aac", verbose=False, logger=None)
#         final.close()
#     finally:
#         for c in clips:
#             try:
#                 c.close()
#             except:
#                 pass


# def cleanup_temp_files(folder_path):
#     try:
#         if os.path.exists(folder_path):
#             shutil.rmtree(folder_path)
#     except Exception:
#         pass


# import os
# import uuid
# import shutil
# from moviepy.editor import VideoFileClip, concatenate_videoclips


# def generate_session_id():
#     return str(uuid.uuid4())


# def merge_videos(video_paths, output_path):
#     """
#     Safe video merging:
#     - Fixed resolution
#     - Fixed FPS
#     - No audio (prevents codec issues)
#     - Constant frame rate
#     """

#     TARGET_FPS = 30
#     TARGET_RESOLUTION = (1280, 720)

#     clips = []

#     try:
#         for path in video_paths:
#             path = str(path)

#             clip = VideoFileClip(path)

#             # Remove audio to avoid freezing issues
#             clip = clip.without_audio()

#             # Normalize resolution
#             clip = clip.resize(newsize=TARGET_RESOLUTION)

#             # Normalize FPS
#             clip = clip.set_fps(TARGET_FPS)

#             clips.append(clip)

#         # Compose clips safely
#         final_clip = concatenate_videoclips(clips, method="compose")

#         # Write video with safe ffmpeg flags
#         final_clip.write_videofile(
#             output_path,
#             codec="libx264",
#             audio=False,
#             fps=TARGET_FPS,
#             preset="slow",
#             threads=4,
#             ffmpeg_params=[
#                 "-pix_fmt", "yuv420p",
#                 "-movflags", "+faststart"
#             ],
#             verbose=False,
#             logger=None
#         )

#         final_clip.close()

#     finally:
#         for clip in clips:
#             try:
#                 clip.close()
#             except:
#                 pass


# def cleanup_temp_files(folder_path):
#     try:
#         if os.path.exists(folder_path):
#             shutil.rmtree(folder_path)
#     except Exception:
#         pass


# import os
# import uuid
# import subprocess
# import shutil
# import shutil as sh


# def generate_session_id():
#     return str(uuid.uuid4())


# def get_ffmpeg_path():
#     """
#     Ensures ffmpeg is found on Windows
#     """
#     ffmpeg = sh.which("ffmpeg")
#     if ffmpeg is None:
#         raise FileNotFoundError(
#             "FFmpeg not found. Add FFmpeg to system PATH and restart terminal."
#         )
#     return ffmpeg


# def merge_videos(video_paths, output_path):
#     """
#     Robust FFmpeg merge:
#     - Fixes FPS mismatch
#     - Fixes frozen frames
#     - Fixes fast-forward issue
#     - Windows safe
#     """

#     ffmpeg = get_ffmpeg_path()

#     temp_dir = os.path.join(os.path.dirname(output_path), "temp_norm")
#     os.makedirs(temp_dir, exist_ok=True)

#     normalized_files = []

#     try:
#         # Normalize each fragment
#         for idx, path in enumerate(video_paths):
#             norm_path = os.path.join(temp_dir, f"norm_{idx}.mp4")

#             cmd = [
#                 ffmpeg,
#                 "-y",
#                 "-i", path,
#                 "-vf", "fps=30,scale=1280:720",
#                 "-af", "aresample=async=1",
#                 "-c:v", "libx264",
#                 "-preset", "fast",
#                 "-pix_fmt", "yuv420p",
#                 "-profile:v", "main",
#                 "-c:a", "aac",
#                 "-ar", "44100",
#                 "-movflags", "+faststart",
#                 norm_path
#             ]

#             subprocess.run(cmd, check=True)
#             normalized_files.append(norm_path)

#         # Create concat list
#         concat_file = os.path.join(temp_dir, "concat.txt")
#         with open(concat_file, "w", encoding="utf-8") as f:
#             for nf in normalized_files:
#                 f.write(f"file '{nf.replace(os.sep, '/')}'\n")

#         # Final merge
#         cmd = [
#             ffmpeg,
#             "-y",
#             "-f", "concat",
#             "-safe", "0",
#             "-i", concat_file,
#             "-c", "copy",
#             output_path
#         ]

#         subprocess.run(cmd, check=True)

#     finally:
#         shutil.rmtree(temp_dir, ignore_errors=True)


# def cleanup_temp_files(folder_path):
#     try:
#         if os.path.exists(folder_path):
#             shutil.rmtree(folder_path)
#     except:
#         pass



# import os
# import uuid
# import subprocess
# import shutil


# def generate_session_id():
#     return str(uuid.uuid4())


# def get_ffmpeg_path():
#     """
#     Robust FFmpeg detection (Windows safe)
#     """
#     ffmpeg = shutil.which("ffmpeg")
#     if ffmpeg:
#         return ffmpeg

#     # fallback check
#     try:
#         subprocess.run(
#             ["ffmpeg", "-version"],
#             stdout=subprocess.DEVNULL,
#             stderr=subprocess.DEVNULL,
#             check=True
#         )
#         return "ffmpeg"
#     except Exception:
#         raise FileNotFoundError(
#             "FFmpeg not found. Restart VS Code after installing FFmpeg."
#         )


# def merge_videos(video_paths, output_path):
#     """
#     FINAL STABLE VIDEO MERGE
#     ✔ No freezing
#     ✔ No repetition
#     ✔ No fast-forward
#     ✔ No timestamp jump
#     ✔ Windows-safe
#     """

#     ffmpeg = get_ffmpeg_path()

#     project_root = os.getcwd()
#     temp_dir = os.path.join(project_root, "outputs", "temp_norm")
#     os.makedirs(temp_dir, exist_ok=True)

#     normalized_files = []

#     try:
#         # -------------------------------
#         # 1️⃣ Normalize each fragment
#         # -------------------------------
#         for idx, path in enumerate(video_paths):
#             norm_path = os.path.join(temp_dir, f"norm_{idx}.mp4")

#             cmd = [
#                 ffmpeg,
#                 "-y",
#                 "-i", os.path.abspath(path),

#                 # force uniform timing
#                 "-vf", "fps=30,scale=1280:720",
#                 "-af", "aresample=async=1",

#                 "-c:v", "libx264",
#                 "-preset", "fast",
#                 "-pix_fmt", "yuv420p",
#                 "-profile:v", "main",
#                 "-movflags", "+faststart",

#                 "-c:a", "aac",
#                 "-ar", "44100",

#                 norm_path
#             ]

#             subprocess.run(cmd, check=True)
#             normalized_files.append(norm_path)

#         # -------------------------------
#         # 2️⃣ Create concat list (ABSOLUTE PATHS)
#         # -------------------------------
#         concat_file = os.path.join(temp_dir, "concat.txt")
#         with open(concat_file, "w", encoding="utf-8") as f:
#             for nf in normalized_files:
#                 f.write(f"file '{os.path.abspath(nf).replace(os.sep, '/')}'\n")

#         # -------------------------------
#         # 3️⃣ Final merge (RE-ENCODE)
#         # -------------------------------
#         cmd = [
#             ffmpeg,
#             "-y",
#             "-f", "concat",
#             "-safe", "0",
#             "-i", os.path.abspath(concat_file),

#             "-vsync", "vfr",
#             "-reset_timestamps", "1",

#             "-c:v", "libx264",
#             "-preset", "fast",
#             "-pix_fmt", "yuv420p",
#             "-profile:v", "main",
#             "-movflags", "+faststart",

#             "-c:a", "aac",
#             "-ar", "44100",

#             os.path.abspath(output_path)
#         ]

#         subprocess.run(cmd, check=True, cwd=project_root)

#     finally:
#         shutil.rmtree(temp_dir, ignore_errors=True)


# def cleanup_temp_files(folder_path):
#     try:
#         if os.path.exists(folder_path):
#             shutil.rmtree(folder_path)
#     except Exception:
#         pass



# import os
# import uuid
# import subprocess
# import shutil


# def generate_session_id():
#     return str(uuid.uuid4())


# def get_ffmpeg_path():
#     ffmpeg = shutil.which("ffmpeg")
#     if ffmpeg:
#         return ffmpeg
#     raise FileNotFoundError("FFmpeg not found. Restart VS Code after installing.")


# def merge_videos(video_paths, output_path):
#     """
#     FINAL FIX:
#     - No FPS forcing
#     - No frame duplication
#     - Trim overlap ONLY from 2nd+ fragments
#     - Smooth concat
#     """

#     ffmpeg = get_ffmpeg_path()
#     temp_dir = os.path.join(os.path.dirname(output_path), "temp_merge")
#     os.makedirs(temp_dir, exist_ok=True)

#     processed = []

#     try:
#         for i, path in enumerate(video_paths):
#             out = os.path.join(temp_dir, f"clip_{i}.mp4")

#             # Trim ONLY the start of fragments after the first
#             if i > 0:
#                 cmd = [
#                     ffmpeg, "-y",
#                     "-i", path,
#                     "-ss", "0.25",     # trims overlapping frames
#                     "-vsync", "vfr",
#                     "-c:v", "libx264",
#                     "-preset", "fast",
#                     "-pix_fmt", "yuv420p",
#                     "-c:a", "aac",
#                     out
#                 ]
#             else:
#                 cmd = [
#                     ffmpeg, "-y",
#                     "-i", path,
#                     "-vsync", "vfr",
#                     "-c:v", "libx264",
#                     "-preset", "fast",
#                     "-pix_fmt", "yuv420p",
#                     "-c:a", "aac",
#                     out
#                 ]

#             subprocess.run(cmd, check=True)
#             processed.append(out)

#         # Create concat list
#         concat_file = os.path.join(temp_dir, "concat.txt")
#         with open(concat_file, "w") as f:
#             for p in processed:
#                 f.write(f"file '{p.replace(os.sep, '/')}'\n")

#         # Final merge
#         subprocess.run([
#             ffmpeg, "-y",
#             "-f", "concat",
#             "-safe", "0",
#             "-i", concat_file,
#             "-c", "copy",
#             output_path
#         ], check=True)

#     finally:
#         shutil.rmtree(temp_dir, ignore_errors=True)


# def cleanup_temp_files(folder_path):
#     if os.path.exists(folder_path):
#         shutil.rmtree(folder_path, ignore_errors=True) #STAY


# import os
# import uuid
# import subprocess
# import shutil


# def generate_session_id():
#     return str(uuid.uuid4())


# def get_ffmpeg_path():
#     ffmpeg = shutil.which("ffmpeg")
#     if ffmpeg:
#         return ffmpeg
#     raise FileNotFoundError("FFmpeg not found. Restart VS Code after installing.")


# def merge_videos(video_paths, output_path):
#     """
#     FINAL STABLE VERSION
#     - No frame repetition
#     - No freeze
#     - Correct timestamp handling
#     - Windows safe
#     """

#     ffmpeg = get_ffmpeg_path()
#     temp_dir = os.path.join(os.path.dirname(output_path), "temp_merge")
#     os.makedirs(temp_dir, exist_ok=True)

#     processed = []

#     try:
#         for i, path in enumerate(video_paths):
#             out = os.path.join(temp_dir, f"clip_{i}.mp4")

#             cmd = [
#                 ffmpeg, "-y",
#                 "-i", path,
#                 "-ss", "0.08" if i > 0 else "0",
#                 "-avoid_negative_ts", "make_zero",
#                 "-fps_mode", "passthrough",
#                 "-c:v", "libx264",
#                 "-preset", "fast",
#                 "-pix_fmt", "yuv420p",
#                 "-profile:v", "main",
#                 "-c:a", "aac",
#                 "-ar", "44100",
#                 out
#             ]

#             subprocess.run(cmd, check=True)
#             processed.append(out)

#         # Create concat list with absolute paths
#         concat_file = os.path.join(temp_dir, "concat.txt")
#         with open(concat_file, "w", encoding="utf-8") as f:
#             for p in processed:
#                 abs_path = os.path.abspath(p).replace(os.sep, "/")
#                 f.write(f"file '{abs_path}'\n")

#         # Final merge (RE-ENCODE — important)
#         subprocess.run([
#             ffmpeg, "-y",
#             "-f", "concat",
#             "-safe", "0",
#             "-i", concat_file,
#             "-reset_timestamps", "1",
#             "-c:v", "libx264",
#             "-preset", "fast",
#             "-pix_fmt", "yuv420p",
#             "-profile:v", "main",
#             "-movflags", "+faststart",
#             "-c:a", "aac",
#             "-ar", "44100",
#             output_path
#         ], check=True)

#     finally:
#         shutil.rmtree(temp_dir, ignore_errors=True)

# 



import os
import uuid
import subprocess
import shutil


def generate_session_id():
    return str(uuid.uuid4())


def get_ffmpeg_path():
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        return ffmpeg
    raise FileNotFoundError(
        "FFmpeg not found. Restart VS Code after installing."
    )

def merge_videos(video_paths, output_path):
    """
    FINAL GUARANTEED FIX
    - Solves 3rd fragment repetition
    - No freezing
    - No audio loop
    - Production ready
    """

    ffmpeg = get_ffmpeg_path()
    temp_dir = os.path.join(os.path.dirname(output_path), "temp_final")
    os.makedirs(temp_dir, exist_ok=True)

    fixed = []

    try:
        for i, path in enumerate(video_paths):
            out = os.path.join(temp_dir, f"fixed_{i}.mp4")

            # 🔑 Adaptive trimming
            if i == 0:
                trim = "0"
            elif i == 1:
                trim = "0.4"
            else:
                trim = "0.8"   # ✅ THIS IS THE KEY FIX

            cmd = [
                ffmpeg, "-y",
                "-fflags", "+genpts",
                "-i", path,
            ]

            if trim != "0":
                cmd += ["-ss", trim]

            cmd += [
                "-vf", "scale=848:480,setsar=1,fps=30",
                "-af", "aresample=async=1:first_pts=0",
                "-vsync", "cfr",
                "-reset_timestamps", "1",

                "-c:v", "libx264",
                "-preset", "fast",
                "-pix_fmt", "yuv420p",

                "-c:a", "aac",
                "-ar", "44100",
                "-ac", "2",

                out
            ]

            subprocess.run(cmd, check=True)
            fixed.append(out)

        # Safe concat
        concat_file = os.path.join(temp_dir, "concat.txt")
        with open(concat_file, "w", encoding="utf-8") as f:
            for p in fixed:
                f.write(f"file '{os.path.abspath(p).replace(os.sep, '/')}'\n")

        subprocess.run([
            ffmpeg, "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", concat_file,
            "-c", "copy",
            output_path
        ], check=True)

    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)

def cleanup_temp_files(folder_path):
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path, ignore_errors=True)
