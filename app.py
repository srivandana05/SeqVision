# import os
# import json
# import uuid
# from pathlib import Path
# from flask import Flask, render_template, request, jsonify, send_file
# from flask_cors import CORS
# from werkzeug.utils import secure_filename
# import numpy as np

# from ml_engine import (
#     create_feature_vector,
#     load_or_create_model,
#     predict_adjacency_matrix,
#     greedy_sequence_reconstruction,
#     refine_sequence_with_swaps,
#     compute_sequence_score
# )
# from utils import merge_videos

# app = Flask(__name__)
# CORS(app)

# UPLOAD_FOLDER = 'uploads'
# OUTPUT_FOLDER = 'outputs'
# ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv', 'flv', 'wmv', 'webm'}
# MAX_FILE_SIZE = 500 * 1024 * 1024

# os.makedirs(UPLOAD_FOLDER, exist_ok=True)
# os.makedirs(OUTPUT_FOLDER, exist_ok=True)
# os.makedirs('models', exist_ok=True)

# app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
# app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# model, scaler = load_or_create_model()


# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# def cleanup_session_files(session_id):
#     """Clean up uploaded and processed files for a session."""
#     session_upload_dir = os.path.join(UPLOAD_FOLDER, session_id)
#     session_output_dir = os.path.join(OUTPUT_FOLDER, session_id)

#     import shutil
#     for directory in [session_upload_dir, session_output_dir]:
#         if os.path.exists(directory):
#             try:
#                 shutil.rmtree(directory)
#             except:
#                 pass


# @app.route('/')
# def index():
#     """Render upload page."""
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     """Handle video fragment uploads and sequence reconstruction."""
#     try:
#         if 'videos' not in request.files:
#             return jsonify({'error': 'No video files provided'}), 400

#         files = request.files.getlist('videos')

#         if len(files) < 2:
#             return jsonify({'error': 'Please upload at least 2 video fragments'}), 400

#         session_id = str(uuid.uuid4())
#         session_upload_dir = os.path.join(UPLOAD_FOLDER, session_id)
#         os.makedirs(session_upload_dir, exist_ok=True)

#         uploaded_paths = []
#         for file in files:
#             if file and file.filename and allowed_file(file.filename):
#                 filename = secure_filename(file.filename)
#                 unique_filename = f"{len(uploaded_paths)}_{filename}"
#                 filepath = os.path.join(session_upload_dir, unique_filename)
#                 file.save(filepath)
#                 uploaded_paths.append(filepath)

#         if len(uploaded_paths) < 2:
#             cleanup_session_files(session_id)
#             return jsonify({'error': 'Please upload at least 2 valid video files'}), 400

#         features_list = []
#         for video_path in uploaded_paths:
#             try:
#                 features = create_feature_vector(video_path)
#                 features_list.append(features)
#             except Exception as e:
#                 cleanup_session_files(session_id)
#                 return jsonify({'error': f'Error processing video: {str(e)}'}), 400

#         adjacency_matrix = predict_adjacency_matrix(model, scaler, features_list)

#         initial_sequence = greedy_sequence_reconstruction(adjacency_matrix)
#         refined_sequence = refine_sequence_with_swaps(initial_sequence, adjacency_matrix)

#         sequence_score = compute_sequence_score(refined_sequence, adjacency_matrix)

#         sorted_paths = [uploaded_paths[i] for i in refined_sequence]
#         session_output_dir = os.path.join(OUTPUT_FOLDER, session_id)
#         os.makedirs(session_output_dir, exist_ok=True)

#         output_video_path = os.path.join(session_output_dir, 'reconstructed.mp4')

#         try:
#             merge_videos(sorted_paths, output_video_path)
#         except Exception as e:
#             cleanup_session_files(session_id)
#             return jsonify({'error': f'Error merging videos: {str(e)}'}), 400

#         result = {
#             'session_id': session_id,
#             'sequence': [int(i) for i in refined_sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'sequence_score': float(sequence_score),
#             'num_fragments': len(uploaded_paths),
#             'fragment_names': [os.path.basename(uploaded_paths[i]) for i in range(len(uploaded_paths))]
#         }

#         return jsonify(result), 200

#     except Exception as e:
#         return jsonify({'error': f'Server error: {str(e)}'}), 500


# @app.route('/result', methods=['GET'])
# def result():
#     """Render results page."""
#     return render_template('result.html')


# @app.route('/download/<session_id>', methods=['GET'])
# def download(session_id):
#     """Download reconstructed video."""
#     try:
#         output_video_path = os.path.join(OUTPUT_FOLDER, session_id, 'reconstructed.mp4')

#         if not os.path.exists(output_video_path):
#             return jsonify({'error': 'Video file not found'}), 404

#         def cleanup_after_send(response):
#             try:
#                 cleanup_session_files(session_id)
#             except:
#                 pass
#             return response

#         return send_file(
#             output_video_path,
#             as_attachment=True,
#             download_name='reconstructed_video.mp4',
#             mimetype='video/mp4'
#         )

#     except Exception as e:
#         return jsonify({'error': f'Download error: {str(e)}'}), 500


# @app.errorhandler(413)
# def file_too_large(e):
#     return jsonify({'error': f'File too large. Maximum size is {MAX_FILE_SIZE / (1024*1024):.0f}MB'}), 413


# @app.errorhandler(500)
# def internal_error(e):
#     return jsonify({'error': 'Internal server error'}), 500


# if __name__ == '__main__':
#     app.run(debug=True, host='127.0.0.1', port=5000)


#correct code dont undo it
# import os
# from flask import Flask, render_template, request, jsonify, send_file
# from werkzeug.utils import secure_filename
# from ml_engine.feature_extractor import FeatureExtractor
# from ml_engine.model import AdjacencyPredictor
# from ml_engine.sequence_reconstructor import SequenceReconstructor
# from utils import generate_session_id, merge_videos, cleanup_temp_files

# app = Flask(__name__)
# BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# app.config['UPLOAD_FOLDER'] = os.path.join(BASE_DIR, 'uploads')
# app.config['OUTPUT_FOLDER'] = os.path.join(BASE_DIR, 'outputs')
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# sessions = {}


# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     try:
#         if 'videos' not in request.files:
#             return jsonify({'error': 'No videos provided'}), 400

#         files = request.files.getlist('videos')
#         if len(files) < 2:
#             return jsonify({'error': 'Please upload at least 2 video fragments'}), 400

#         session_id = generate_session_id()
#         session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
#         os.makedirs(session_folder, exist_ok=True)

#         video_paths = []
#         original_filenames = []

#         for idx, file in enumerate(files):
#             if file and allowed_file(file.filename):
#                 filename = secure_filename(file.filename)
#                 original_filenames.append(filename)

#                 save_name = f"video_{idx}.mp4"
#                 save_path = os.path.join(session_folder, save_name)

#                 # write file to disk
#                 file.save(save_path)

#                 # store absolute path (normalized)
#                 video_paths.append(os.path.abspath(save_path))

#         print("\nUPLOADED PATHS:")
#         for p in video_paths:
#             print(p, "| type:", type(p))
#         print()

#         if len(video_paths) < 2:
#             return jsonify({'error': 'Not enough valid video files'}), 400

#         print(f"Extracting features for {len(video_paths)} videos...")
#         feature_extractor = FeatureExtractor()
#         features_list = []
#         for video_path in video_paths:
#             features = feature_extractor.extract_features(video_path)
#             features_list.append(features)

#         print("Training Random Forest model...")
#         predictor = AdjacencyPredictor()
#         adjacency_matrix = predictor.predict_adjacency_matrix(features_list)

#         print("Reconstructing sequence...")
#         reconstructor = SequenceReconstructor(adjacency_matrix)
#         sequence, score = reconstructor.reconstruct()

#         ordered_paths = [video_paths[i] for i in sequence]
#         output_path = os.path.join(app.config['OUTPUT_FOLDER'], f"{session_id}_merged.mp4")

#         print("Merging videos...")
#         merge_videos(ordered_paths, output_path)

#         sessions[session_id] = {
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames,
#             'output_path': os.path.abspath(output_path),
#             'video_paths': video_paths
#         }

#         # optional cleanup of uploads (comment out if you don't want to remove)
#         # cleanup_temp_files(session_folder)

#         return jsonify({
#             'session_id': session_id,
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames
#         })

#     except Exception as e:
#         print("\nUPLOAD ERROR:", repr(e), "\n")
#         return jsonify({'error': str(e)}), 500


# @app.route('/result/<session_id>')
# def result(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     data = sessions[session_id]
#     return render_template('result.html',
#                            session_id=session_id,
#                            sequence=data['sequence'],
#                            adjacency_matrix=data['adjacency_matrix'],
#                            score=data['score'],
#                            original_filenames=data['original_filenames'])


# @app.route('/download/<session_id>')
# def download(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     output_path = sessions[session_id]['output_path']

#     if not os.path.exists(output_path):
#         return "File not found", 404

#     return send_file(output_path, as_attachment=True, download_name='seqvision_merged.mp4')


# if __name__ == '__main__':
#     print("=" * 60)
#     print("SeqVision - Forensic Video Sequence Reconstruction")
#     print("=" * 60)
#     print("Starting server on http://127.0.0.1:5000")
#     print("=" * 60)
#     app.run(debug=True, host='0.0.0.0', port=5000)

# import os
# os.environ["IMAGEIO_FFMPEG_EXE"] = r"C:\Users\cc\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe"
# from flask import Flask, render_template, request, jsonify, send_file
# from werkzeug.utils import secure_filename

# # Only these 2 are needed now
# from ml_engine import AdjacencyPredictor, SequenceReconstructor
# from utils import generate_session_id, merge_videos, cleanup_temp_files

# app = Flask(__name__)
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# sessions = {}


# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# @app.route('/')
# def home():
#     return render_template('landing.html')


# @app.route('/')
# def upload():
#     return render_template('index.html')


# @app.route('/upload', methods=['POST'])
# def upload():
#     try:
#         if 'videos' not in request.files:
#             return jsonify({'error': 'No videos provided'}), 400

#         files = request.files.getlist('videos')

#         if len(files) < 2:
#             return jsonify({'error': 'Please upload at least 2 video fragments'}), 400

#         # Create session folder
#         session_id = generate_session_id()
#         session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
#         os.makedirs(session_folder, exist_ok=True)

#         video_paths = []
#         original_filenames = []

#         # Save uploaded videos
#         for idx, file in enumerate(files):
#             if file and allowed_file(file.filename):
#                 filename = secure_filename(file.filename)
#                 file_path = os.path.join(session_folder, f"video_{idx}.mp4")
#                 file.save(file_path)

#                 print(f"{file_path} | type: {type(file_path)}")
#                 video_paths.append(file_path)
#                 original_filenames.append(filename)

#         print("\nUPLOADED PATHS:")
#         for p in video_paths:
#             print(p, "| type:", type(p))

#         if len(video_paths) < 2:
#             return jsonify({'error': 'Not enough valid video files'}), 400

#         # -----------------------------------------------------------
#         # 🚀 NEW SSIM-BASED MODEL — no feature extraction needed
#         # -----------------------------------------------------------
#         print("Calculating adjacency scores using SSIM model...")
#         predictor = AdjacencyPredictor()
#         adjacency_matrix = predictor.predict_adjacency_matrix(video_paths)

#         print("Reconstructing sequence...")
#         reconstructor = SequenceReconstructor(adjacency_matrix)
#         sequence, score = reconstructor.reconstruct()

#         # Order videos before merging
#         ordered_paths = [video_paths[i] for i in sequence]
#         output_path = os.path.join(app.config['OUTPUT_FOLDER'], f"{session_id}_merged.mp4")

#         print("Merging videos...")
#         merge_videos(ordered_paths, output_path)

#         # Save session
#         sessions[session_id] = {
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames,
#             'output_path': output_path,
#             'video_paths': video_paths
#         }

#         return jsonify({
#             'session_id': session_id,
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames
#         })

#     except Exception as e:
#         print("\nUPLOAD ERROR:", str(e), "\n")
#         return jsonify({'error': str(e)}), 500


# @app.route('/result/<session_id>')
# def result(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     data = sessions[session_id]
#     return render_template('result.html',
#                            session_id=session_id,
#                            sequence=data['sequence'],
#                            adjacency_matrix=data['adjacency_matrix'],
#                            score=data['score'],
#                            original_filenames=data['original_filenames'])


# @app.route('/download/<session_id>')
# def download(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     output_path = sessions[session_id]['output_path']
#     if not os.path.exists(output_path):
#         return "File not found", 404

#     return send_file(output_path, as_attachment=True, download_name='seqvision_merged.mp4')


# if __name__ == '__main__':
#     print("=" * 60)
#     print("SeqVision - Forensic Video Sequence Reconstruction")
#     print("=" * 60)
#     print("Starting server on http://127.0.0.1:5000")
#     print("=" * 60)
#     app.run(debug=True, host='0.0.0.0', port=5000)





# import os
# os.environ["IMAGEIO_FFMPEG_EXE"] = r"C:\Users\cc\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe"

# from flask import Flask, render_template, request, jsonify, send_file
# from werkzeug.utils import secure_filename

# # ML modules
# from ml_engine import AdjacencyPredictor, SequenceReconstructor
# from utils import generate_session_id, merge_videos, cleanup_temp_files

# app = Flask(__name__)

# # Configuration
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

# # Create folders if they don't exist
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# # Store sessions
# sessions = {}


# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# # --------------------------------------------------
# # Landing Page
# # --------------------------------------------------
# @app.route('/')
# def home():
#     return render_template('landing.html')


# # --------------------------------------------------
# # Upload Page
# # --------------------------------------------------
# @app.route('/upload')
# def upload_page():
#     return render_template('index.html')


# # --------------------------------------------------
# # Process Uploaded Videos
# # --------------------------------------------------
# @app.route('/process', methods=['POST'])
# def upload_videos():
#     try:
#         if 'videos' not in request.files:
#             return jsonify({'error': 'No videos provided'}), 400

#         files = request.files.getlist('videos')

#         if len(files) < 2:
#             return jsonify({'error': 'Please upload at least 2 video fragments'}), 400

#         # Create session folder
#         session_id = generate_session_id()
#         session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
#         os.makedirs(session_folder, exist_ok=True)

#         video_paths = []
#         original_filenames = []

#         # Save uploaded videos
#         for idx, file in enumerate(files):
#             if file and allowed_file(file.filename):

#                 filename = secure_filename(file.filename)
#                 file_path = os.path.join(session_folder, f"video_{idx}.mp4")

#                 file.save(file_path)

#                 video_paths.append(file_path)
#                 original_filenames.append(filename)

#         if len(video_paths) < 2:
#             return jsonify({'error': 'Not enough valid video files'}), 400

#         # ------------------------------------------
#         # ML MODEL - Adjacency Prediction
#         # ------------------------------------------
#         print("Calculating adjacency scores using SSIM model...")

#         predictor = AdjacencyPredictor()
#         adjacency_matrix = predictor.predict_adjacency_matrix(video_paths)

#         # ------------------------------------------
#         # Sequence Reconstruction
#         # ------------------------------------------
#         print("Reconstructing sequence...")

#         reconstructor = SequenceReconstructor(adjacency_matrix)
#         sequence, score = reconstructor.reconstruct()

#         # Order videos correctly
#         ordered_paths = [video_paths[i] for i in sequence]

#         output_path = os.path.join(
#             app.config['OUTPUT_FOLDER'],
#             f"{session_id}_merged.mp4"
#         )

#         # Merge videos
#         print("Merging videos...")
#         merge_videos(ordered_paths, output_path)

#         # Save session data
#         sessions[session_id] = {
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames,
#             'output_path': output_path,
#             'video_paths': video_paths
#         }

#         return jsonify({
#             'session_id': session_id,
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames
#         })

#     except Exception as e:
#         print("\nUPLOAD ERROR:", str(e), "\n")
#         return jsonify({'error': str(e)}), 500


# # --------------------------------------------------
# # Result Page
# # --------------------------------------------------
# @app.route('/result/<session_id>')
# def result(session_id):

#     if session_id not in sessions:
#         return "Session not found", 404

#     data = sessions[session_id]

#     return render_template(
#         'result.html',
#         session_id=session_id,
#         sequence=data['sequence'],
#         adjacency_matrix=data['adjacency_matrix'],
#         score=data['score'],
#         original_filenames=data['original_filenames']
#     )


# # --------------------------------------------------
# # Download Final Video
# # --------------------------------------------------
# @app.route('/download/<session_id>')
# def download(session_id):

#     if session_id not in sessions:
#         return "Session not found", 404

#     output_path = sessions[session_id]['output_path']

#     if not os.path.exists(output_path):
#         return "File not found", 404

#     return send_file(
#         output_path,
#         as_attachment=True,
#         download_name='seqvision_merged.mp4'
#     )


# # --------------------------------------------------
# # Run Server
# # --------------------------------------------------
# if __name__ == '__main__':

#     print("=" * 60)
#     print("SeqVision - Forensic Video Sequence Reconstruction")
#     print("=" * 60)
#     print("Starting server on http://127.0.0.1:5000")
#     print("=" * 60)

#     app.run(debug=True, host='0.0.0.0', port=5000)
# import sqlite3
# def init_db():

#     conn = sqlite3.connect("database.db")
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS reconstructions (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         video_hash TEXT UNIQUE,
#         session_id TEXT,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#     )
#     """)

#     conn.commit()
#     conn.close()

# import hashlib
# import os

# # Database functions
# from database import init_db, check_video_exists, save_video

# # FFmpeg path
# os.environ["IMAGEIO_FFMPEG_EXE"] = r"C:\Users\cc\AppData\Local\Microsoft\WinGet\Links\ffmpeg.exe"

# from flask import Flask, render_template, request, jsonify, send_file
# from werkzeug.utils import secure_filename

# # ML modules
# from ml_engine import AdjacencyPredictor, SequenceReconstructor
# from utils import generate_session_id, merge_videos, cleanup_temp_files


# app = Flask(__name__)

# # -----------------------------
# # Initialize Database
# # -----------------------------
# init_db()


# # -----------------------------
# # Configuration
# # -----------------------------
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

# # Create folders
# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# # Store sessions
# sessions = {}


# # -----------------------------
# # Check Allowed File
# # -----------------------------
# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# # -----------------------------
# # Generate Unique Hash
# # -----------------------------
# def generate_hash(files):

#     hash_md5 = hashlib.md5()

#     for file in files:
#         hash_md5.update(file.filename.encode())

#     return hash_md5.hexdigest()


# # --------------------------------------------------
# # Landing Page
# # --------------------------------------------------
# @app.route('/')
# def home():
#     return render_template('landing.html')


# # --------------------------------------------------
# # Upload Page
# # --------------------------------------------------
# @app.route('/upload')
# def upload_page():
#     return render_template('index.html')

# @app.route('/history')
# def history():
#     import sqlite3

#     conn = sqlite3.connect("database.db")
#     cursor = conn.cursor()

#     cursor.execute("""
#     SELECT session_id, output_path, created_at 
#     FROM reconstructions
#     ORDER BY created_at DESC
#     """)

#     videos = cursor.fetchall()
#     conn.close()

#     return render_template("history.html", videos=videos)


# # --------------------------------------------------
# # Process Uploaded Videos
# # --------------------------------------------------
# @app.route('/process', methods=['POST'])
# def upload_videos():

#     try:

#         if 'videos' not in request.files:
#             return jsonify({'error': 'No videos provided'}), 400

#         files = request.files.getlist('videos')

#         if len(files) < 2:
#             return jsonify({'error': 'Please upload at least 2 video fragments'}), 400

#         # --------------------------------------
#         # Generate Hash
#         # --------------------------------------
#         video_hash = generate_hash(files)

#         # Check database
#         existing = check_video_exists(video_hash)

#         if existing:
#             # return jsonify({
#             #     'message': 'Video already reconstructed',
#             #     'download_path': existing[0]
#             # })
#             return jsonify({
#                 "status": "exists",
#                 "message": "Video already reconstructed and stored!"
#              })

#         # --------------------------------------
#         # Create session folder
#         # --------------------------------------
#         session_id = generate_session_id()

#         session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)

#         os.makedirs(session_folder, exist_ok=True)

#         video_paths = []
#         original_filenames = []

#         # Save uploaded videos
#         for idx, file in enumerate(files):

#             if file and allowed_file(file.filename):

#                 filename = secure_filename(file.filename)

#                 file_path = os.path.join(session_folder, f"video_{idx}.mp4")

#                 file.save(file_path)

#                 video_paths.append(file_path)

#                 original_filenames.append(filename)

#         if len(video_paths) < 2:
#             return jsonify({'error': 'Not enough valid video files'}), 400

#         # ------------------------------------------
#         # ML MODEL - Adjacency Prediction
#         # ------------------------------------------
#         print("Calculating adjacency scores using SSIM model...")

#         predictor = AdjacencyPredictor()

#         adjacency_matrix = predictor.predict_adjacency_matrix(video_paths)

#         # ------------------------------------------
#         # Sequence Reconstruction
#         # ------------------------------------------
#         print("Reconstructing sequence...")

#         reconstructor = SequenceReconstructor(adjacency_matrix)

#         sequence, score = reconstructor.reconstruct()

#         # Order videos correctly
#         ordered_paths = [video_paths[i] for i in sequence]

#         output_path = os.path.join(
#             app.config['OUTPUT_FOLDER'],
#             f"{session_id}_merged.mp4"
#         )

#         # ------------------------------------------
#         # Merge Videos
#         # ------------------------------------------
#         print("Merging videos...")

#         merge_videos(ordered_paths, output_path)

#         # ------------------------------------------
#         # Save result in Database
#         # ------------------------------------------
#         save_video(video_hash, session_id, output_path)

#         # ------------------------------------------
#         # Store Session
#         # ------------------------------------------
#         sessions[session_id] = {

#             'sequence': [int(i) for i in sequence],

#             'adjacency_matrix': adjacency_matrix.tolist(),

#             'score': float(score),

#             'original_filenames': original_filenames,

#             'output_path': output_path,

#             'video_paths': video_paths

#         }

#         return jsonify({

#             'session_id': session_id,

#             'sequence': [int(i) for i in sequence],

#             'adjacency_matrix': adjacency_matrix.tolist(),

#             'score': float(score),

#             'original_filenames': original_filenames

#         })

#     except Exception as e:

#         print("\nUPLOAD ERROR:", str(e), "\n")

#         return jsonify({'error': str(e)}), 500


# # --------------------------------------------------
# # Result Page
# # --------------------------------------------------
# @app.route('/result/<session_id>')
# def result(session_id):

#     if session_id not in sessions:
#         return "Session not found", 404

#     data = sessions[session_id]

#     return render_template(
#         'result.html',
#         session_id=session_id,
#         sequence=data['sequence'],
#         adjacency_matrix=data['adjacency_matrix'],
#         score=data['score'],
#         original_filenames=data['original_filenames']
#     )


# # --------------------------------------------------
# # Download Final Video
# # --------------------------------------------------
# @app.route('/download/<session_id>')
# def download(session_id):

#     if session_id not in sessions:
#         return "Session not found", 404

#     output_path = sessions[session_id]['output_path']

#     if not os.path.exists(output_path):
#         return "File not found", 404

#     return send_file(
#         output_path,
#         as_attachment=True,
#         download_name='seqvision_merged.mp4'
#     )


# # --------------------------------------------------
# # Run Server
# # --------------------------------------------------
# if __name__ == '__main__':

#     print("=" * 60)
#     print("SeqVision - Forensic Video Sequence Reconstruction")
#     print("=" * 60)
#     print("Starting server on http://127.0.0.1:5000")
#     print("=" * 60)

#     app.run(debug=True, host='0.0.0.0', port=5000)

# if __name__ == "__main__":

#     init_db()

#     app.run(debug=True)




# import hashlib
# import os
# import sqlite3

# from database import init_db, check_video_exists, save_video, get_all_videos
# from flask import Flask, render_template, request, jsonify, send_file
# from werkzeug.utils import secure_filename

# # ML modules
# from ml_engine import AdjacencyPredictor, SequenceReconstructor
# from utils import generate_session_id, merge_videos

# app = Flask(__name__)

# # -----------------------------
# # CONFIG
# # -----------------------------
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# sessions = {}

# # -----------------------------
# # DATABASE INIT
# # -----------------------------
# def init_db():
#     conn = sqlite3.connect("database.db")
#     cursor = conn.cursor()

#     cursor.execute("""
#     CREATE TABLE IF NOT EXISTS reconstructions (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         video_hash TEXT UNIQUE,
#         session_id TEXT,
#         output_path TEXT,
#         created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
#     )
#     """)

#     conn.commit()
#     conn.close()

# init_db()

# # -----------------------------
# # DATABASE FUNCTIONS
# # -----------------------------
# def check_video_exists(video_hash):
#     conn = sqlite3.connect("database.db")
#     cursor = conn.cursor()

#     cursor.execute("SELECT session_id FROM reconstructions WHERE video_hash=?", (video_hash,))
#     result = cursor.fetchone()

#     conn.close()
#     return result


# def save_video(video_hash, session_id, output_path):
#     conn = sqlite3.connect("database.db")
#     cursor = conn.cursor()

#     cursor.execute("""
#     INSERT OR IGNORE INTO reconstructions (video_hash, session_id, output_path)
#     VALUES (?, ?, ?)
#     """, (video_hash, session_id, output_path))

#     conn.commit()
#     conn.close()

# # -----------------------------
# # HELPERS
# # -----------------------------
# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# def generate_hash(files):
#     hash_md5 = hashlib.md5()

#     for file in files:
#         file.seek(0)
#         hash_md5.update(file.read())
#         file.seek(0)

#     return hash_md5.hexdigest()

# # -----------------------------
# # ROUTES
# # -----------------------------
# @app.route('/')
# def home():
#     return render_template('landing.html')


# @app.route('/upload')
# def upload_page():
#     return render_template('index.html')


# @app.route('/history')
# def history():
#     conn = sqlite3.connect("database.db")
#     cursor = conn.cursor()

#     cursor.execute("""
#     SELECT session_id, output_path, created_at 
#     FROM reconstructions
#     ORDER BY created_at DESC
#     """)

#     videos = cursor.fetchall()
#     conn.close()

#     return render_template("history.html", videos=videos)

# # -----------------------------
# # PROCESS VIDEOS
# # -----------------------------
# @app.route('/process', methods=['POST'])
# def upload_videos():
#     try:

#         if 'videos' not in request.files:
#             return jsonify({'error': 'No videos provided'}), 400

#         files = request.files.getlist('videos')

#         if len(files) < 2:
#             return jsonify({'error': 'Upload at least 2 videos'}), 400

#         # HASH CHECK
#         video_hash = generate_hash(files)

#         existing = check_video_exists(video_hash)

#         if existing:
#             return jsonify({
#                 "status": "exists",
#                 "message": "Already reconstructed"
#             })

#         # SESSION
#         session_id = generate_session_id()
#         session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
#         os.makedirs(session_folder, exist_ok=True)

#         video_paths = []
#         original_filenames = []

#         # SAVE FILES (FIXED)
#         for idx, file in enumerate(files):

#             if file and allowed_file(file.filename):

#                 filename = secure_filename(file.filename)
#                 ext = filename.split('.')[-1]

#                 file_path = os.path.join(session_folder, f"video_{idx}.{ext}")

#                 file.save(file_path)

#                 # SKIP EMPTY FILE
#                 if os.path.getsize(file_path) == 0:
#                     print("Skipping empty:", filename)
#                     continue

#                 video_paths.append(file_path)
#                 original_filenames.append(filename)

#         if len(video_paths) < 2:
#             return jsonify({'error': 'Not enough valid videos'}), 400

#         # ML
#         predictor = AdjacencyPredictor()
#         adjacency_matrix = predictor.predict_adjacency_matrix(video_paths)

#         reconstructor = SequenceReconstructor(adjacency_matrix)
#         sequence, score = reconstructor.reconstruct()

#         ordered_paths = [video_paths[i] for i in sequence]

#         output_path = os.path.join(
#             app.config['OUTPUT_FOLDER'],
#             f"{session_id}_merged.mp4"
#         )

#         # MERGE
#         merge_videos(ordered_paths, output_path)

#         # SAVE DB
#         save_video(video_hash, session_id, output_path)

#         # STORE SESSION
#         sessions[session_id] = {
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames,
#             'output_path': output_path
#         }

#         return jsonify({
#             'session_id': session_id,
#             'sequence': [int(i) for i in sequence],
#             'score': float(score)
#         })

#     except Exception as e:
#         print("ERROR:", str(e))
#         return jsonify({'error': str(e)}), 500

# # -----------------------------
# # RESULT
# # -----------------------------
# @app.route('/result/<session_id>')
# def result(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     data = sessions[session_id]

#     return render_template(
#         'result.html',
#         session_id=session_id,
#         sequence=data['sequence'],
#         adjacency_matrix=data['adjacency_matrix'],
#         score=data['score'],
#         original_filenames=data['original_filenames']
#     )

# # -----------------------------
# # DOWNLOAD
# # -----------------------------
# @app.route('/download/<session_id>')
# def download(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     path = sessions[session_id]['output_path']

#     if not os.path.exists(path):
#         return "File missing", 404

#     return send_file(path, as_attachment=True, download_name="seqvision.mp4")

# # -----------------------------
# # RUN
# # -----------------------------
# if __name__ == '__main__':
#     print("Server running at http://127.0.0.1:5000")
#     app.run(debug=True)




# import hashlib
# import os

# from flask import Flask, render_template, request, jsonify, send_file
# from werkzeug.utils import secure_filename

# # DATABASE (ONLY THIS — no sqlite here)
# from database import init_db, check_video_exists, save_video, get_all_videos

# # ML modules
# from ml_engine import AdjacencyPredictor, SequenceReconstructor
# from utils import generate_session_id, merge_videos

# app = Flask(__name__)

# # -----------------------------
# # CONFIG
# # -----------------------------
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# # Store session data temporarily
# sessions = {}

# # -----------------------------
# # INIT DB
# # -----------------------------
# init_db()

# # -----------------------------
# # HELPERS
# # -----------------------------
# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# def generate_hash(files):
#     hash_md5 = hashlib.md5()

#     for file in files:
#         while True:
#             chunk = file.read(8192)
#             if not chunk:
#                 break
#             hash_md5.update(chunk)
#         file.seek(0)  # VERY IMPORTANT

#     return hash_md5.hexdigest()

# # -----------------------------
# # ROUTES
# # -----------------------------
# @app.route('/')
# def home():
#     return render_template('landing.html')


# @app.route('/upload')
# def upload_page():
#     return render_template('index.html')


# @app.route('/history')
# def history():
#     videos = get_all_videos()
#     return render_template("history.html", videos=videos)

# # -----------------------------
# # PROCESS VIDEOS
# # -----------------------------
# @app.route('/process', methods=['POST'])
# def upload_videos():
#     try:

#         if 'videos' not in request.files:
#             return jsonify({'error': 'No videos provided'}), 400

#         files = request.files.getlist('videos')

#         if len(files) < 2:
#             return jsonify({'error': 'Upload at least 2 videos'}), 400

#         # -----------------------------
#         # HASH CHECK
#         # -----------------------------
#         video_hash = generate_hash(files)

#         existing = check_video_exists(video_hash)

#         if existing:
#             session_id, output_path = existing

#             return jsonify({
#                 "status": "exists",
#                 "session_id": session_id,
#                 "message": "Already Processed"
#             })

#         # -----------------------------
#         # NEW SESSION
#         # -----------------------------
#         session_id = generate_session_id()
#         session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
#         os.makedirs(session_folder, exist_ok=True)

#         video_paths = []
#         original_filenames = []

#         # -----------------------------
#         # SAVE FILES
#         # -----------------------------
#         for idx, file in enumerate(files):

#             if file and allowed_file(file.filename):

#                 filename = secure_filename(file.filename)
#                 ext = filename.split('.')[-1]

#                 file_path = os.path.join(session_folder, f"video_{idx}.{ext}")
#                 file.save(file_path)

#                 if os.path.getsize(file_path) == 0:
#                     print("Skipping empty:", filename)
#                     continue

#                 video_paths.append(file_path)
#                 original_filenames.append(filename)

#         if len(video_paths) < 2:
#             return jsonify({'error': 'Not enough valid videos'}), 400

#         # -----------------------------
#         # ML PROCESS
#         # -----------------------------
#         predictor = AdjacencyPredictor()
#         adjacency_matrix = predictor.predict_adjacency_matrix(video_paths)

#         reconstructor = SequenceReconstructor(adjacency_matrix)
#         sequence, score = reconstructor.reconstruct()

#         ordered_paths = [video_paths[i] for i in sequence]

#         output_path = os.path.join(
#             app.config['OUTPUT_FOLDER'],
#             f"{session_id}_merged.mp4"
#         )

#         # -----------------------------
#         # MERGE VIDEOS
#         # -----------------------------
#         merge_videos(ordered_paths, output_path)

#         # -----------------------------
#         # SAVE TO DATABASE ✅
#         # -----------------------------
#         print("Saving to DB:", video_hash, session_id, output_path)
#         save_video(video_hash, session_id, output_path)

#         # -----------------------------
#         # STORE SESSION (TEMP)
#         # -----------------------------
#         sessions[session_id] = {
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames,
#             'output_path': output_path
#         }

#         return jsonify({
#             'session_id': session_id,
#             'sequence': [int(i) for i in sequence],
#             'score': float(score)
#         })

#     except Exception as e:
#         print("ERROR:", str(e))
#         return jsonify({'error': str(e)}), 500

# # -----------------------------
# # RESULT PAGE
# # -----------------------------
# @app.route('/result/<session_id>')
# def result(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     data = sessions[session_id]

#     return render_template(
#         'result.html',
#         session_id=session_id,
#         sequence=data['sequence'],
#         adjacency_matrix=data['adjacency_matrix'],
#         score=data['score'],
#         original_filenames=data['original_filenames']
#     )

# # -----------------------------
# # DOWNLOAD
# # -----------------------------
# @app.route('/download/<session_id>')
# def download(session_id):
#     if session_id not in sessions:
#         return "Session not found", 404

#     path = sessions[session_id]['output_path']

#     if not os.path.exists(path):
#         return "File missing", 404

#     return send_file(path, as_attachment=True, download_name="seqvision.mp4")

# # -----------------------------
# # RUN
# # -----------------------------
# if __name__ == '__main__':
#     print("Server running at http://127.0.0.1:5000")
#     app.run(debug=True)


# import hashlib
# import os

# from flask import Flask, render_template, request, jsonify, send_file
# from werkzeug.utils import secure_filename
# from flask import send_file

# # DATABASE
# from database import init_db, check_video_exists, save_video, get_all_videos

# # ML modules
# from ml_engine import AdjacencyPredictor, SequenceReconstructor
# from utils import generate_session_id, merge_videos
# from database import delete_video
# from database import get_video_by_session
# app = Flask(__name__)

# # -----------------------------
# # CONFIG
# # -----------------------------
# app.config['UPLOAD_FOLDER'] = 'uploads'
# app.config['OUTPUT_FOLDER'] = 'outputs'
# app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
# app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

# os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
# os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# sessions = {}

# # -----------------------------
# # INIT DB
# # -----------------------------
# init_db()

# # -----------------------------
# # HELPERS
# # -----------------------------
# def allowed_file(filename):
#     return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


# def generate_hash(files):
#     hash_md5 = hashlib.md5()

#     for file in files:
#         while True:
#             chunk = file.read(8192)
#             if not chunk:
#                 break
#             hash_md5.update(chunk)
#         file.seek(0)

#     return hash_md5.hexdigest()

# # -----------------------------
# # ROUTES
# # -----------------------------
# @app.route('/')
# def home():
#     return render_template('landing.html')


# @app.route('/upload')
# def upload_page():
#     return render_template('index.html')


# @app.route('/history')
# def history():
#     videos = get_all_videos()
#     return render_template("history.html", videos=videos)

# @app.route('/delete/<session_id>', methods=['POST'])
# def delete(session_id):
#     try:
#         output_path = delete_video(session_id)

#         if output_path:
#             # delete file from outputs folder
#             if os.path.exists(output_path):
#                 os.remove(output_path)

#             return jsonify({"message": "Deleted successfully"})
#         else:
#             return jsonify({"error": "Not found"}), 404

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
    


# @app.route('/video/<session_id>')
# def stream_video(session_id):
#     from database import get_video_by_session

#     video = get_video_by_session(session_id)

#     if not video:
#         return "Not found", 404

#     path = video[2] if len(video) > 2 else video[1]

#     print("Serving:", path)  # DEBUG

#     if not os.path.exists(path):
#         return "File missing", 404

#     return send_file(path, mimetype='video/mp4', conditional=True)

# # -----------------------------
# # PROCESS VIDEOS
# # -----------------------------
# @app.route('/process', methods=['POST'])
# def upload_videos():
#     try:
#         if 'videos' not in request.files:
#             return jsonify({'error': 'No videos provided'}), 400

#         files = request.files.getlist('videos')

#         if len(files) < 2:
#             return jsonify({'error': 'Upload at least 2 videos'}), 400

#         # -----------------------------
#         # HASH CHECK
#         # -----------------------------
#         video_hash = generate_hash(files)

#         existing = check_video_exists(video_hash)

#         if existing:
#             session_id, output_path = existing

#             return jsonify({
#                 "status": "exists",
#                 "session_id": session_id,
#                 "message": "Already Processed"
#             })

#         # -----------------------------
#         # NEW SESSION
#         # -----------------------------
#         session_id = generate_session_id()
#         session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
#         os.makedirs(session_folder, exist_ok=True)

#         video_paths = []
#         original_filenames = []

#         # -----------------------------
#         # SAVE FILES
#         # -----------------------------
#         for idx, file in enumerate(files):

#             if file and allowed_file(file.filename):

#                 filename = secure_filename(file.filename)
#                 ext = filename.split('.')[-1]

#                 file_path = os.path.join(session_folder, f"video_{idx}.{ext}")
#                 file.save(file_path)

#                 # ✅ VALIDATION
#                 if not os.path.exists(file_path) or os.path.getsize(file_path) < 1000:
#                     print("Skipping corrupted file:", filename)
#                     continue

#                 print("Saved:", file_path, "Size:", os.path.getsize(file_path))

#                 video_paths.append(file_path)
#                 original_filenames.append(filename)

#         # ✅ FINAL CHECK
#         if len(video_paths) < 2:
#             return jsonify({'error': 'Not enough valid videos'}), 400

#         # -----------------------------
#         # ML PROCESS
#         # -----------------------------
#         predictor = AdjacencyPredictor()
#         adjacency_matrix = predictor.predict_adjacency_matrix(video_paths)

#         reconstructor = SequenceReconstructor(adjacency_matrix)
#         sequence, score = reconstructor.reconstruct()

#         ordered_paths = [video_paths[i] for i in sequence]

#         output_path = os.path.join(
#             app.config['OUTPUT_FOLDER'],
#             f"{session_id}_merged.mp4"
#         )

#         # -----------------------------
#         # MERGE VIDEOS
#         # -----------------------------
#         merge_videos(ordered_paths, output_path)

#         # -----------------------------
#         # SAVE TO DATABASE
#         # -----------------------------
#         print("Saving to DB:", video_hash, session_id, output_path)
#         save_video(video_hash, session_id, output_path)

#         # -----------------------------
#         # STORE SESSION
#         # -----------------------------
#         sessions[session_id] = {
#             'sequence': [int(i) for i in sequence],
#             'adjacency_matrix': adjacency_matrix.tolist(),
#             'score': float(score),
#             'original_filenames': original_filenames,
#             'output_path': output_path
#         }

#         return jsonify({
#             'session_id': session_id,
#             'sequence': [int(i) for i in sequence],
#             'score': float(score)
#         })

#     except Exception as e:
#         print("ERROR:", str(e))
#         return jsonify({'error': str(e)}), 500

# # -----------------------------
# # RESULT PAGE
# # -----------------------------
# @app.route('/result/<session_id>')
# def result(session_id):

#     # ✅ FIRST: check in memory (fresh processed data)
#     if session_id in sessions:
#         data = sessions[session_id]

#         return render_template(
#             'result.html',
#             session_id=session_id,
#             sequence=data.get('sequence', []),
#             adjacency_matrix=data.get('adjacency_matrix', []),
#             score=data.get('score', 0),
#             original_filenames=data.get('original_filenames', [])
#         )

#     # ✅ SECOND: fallback to database (old sessions)
#     video = get_video_by_session(session_id)

#     if not video:
#         return "Session not found", 404

#     # DB only has output_path → no ML data
#     return render_template(
#         'result.html',
#         session_id=session_id,
#         sequence=[],
#         adjacency_matrix=[],
#         score=0,
#         original_filenames=[]
#     )
# # -----------------------------
# # DOWNLOAD
# # -----------------------------
# @app.route('/download/<session_id>')
# def download(session_id):
#     video = get_video_by_session(session_id)

#     if not video:
#         return "Not found", 404

#     path = video[1]  # output_path

#     if not os.path.exists(path):
#         return "File missing", 404

#     return send_file(path, as_attachment=True, download_name="seqvision.mp4")



# # -----------------------------
# # RUN
# # -----------------------------
# if __name__ == '__main__':
#     print("Server running at http://127.0.0.1:5000")
#     app.run(debug=True)


import hashlib
import os

from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
from flask import send_file

# DATABASE
from database import init_db, check_video_exists, save_video, get_all_videos

# ML modules
from ml_engine import AdjacencyPredictor, SequenceReconstructor
from utils import generate_session_id, merge_videos
from database import delete_video
from database import get_video_by_session
app = Flask(__name__)

# -----------------------------
# CONFIG
# -----------------------------
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'outputs'
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024
app.config['ALLOWED_EXTENSIONS'] = {'mp4', 'avi', 'mov', 'mkv'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

sessions = {}

# -----------------------------
# INIT DB
# -----------------------------
init_db()

# -----------------------------
# HELPERS
# -----------------------------
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def generate_hash(files):
    hash_md5 = hashlib.md5()

    for file in files:
        while True:
            chunk = file.read(8192)
            if not chunk:
                break
            hash_md5.update(chunk)
        file.seek(0)

    return hash_md5.hexdigest()

# -----------------------------
# ROUTES
# -----------------------------
@app.route('/')
def home():
    return render_template('landing.html')


@app.route('/upload')
def upload_page():
    return render_template('index.html')


@app.route('/history')
def history():
    videos = get_all_videos()
    return render_template("history.html", videos=videos)

@app.route('/delete/<session_id>', methods=['POST'])
def delete(session_id):
    try:
        output_path = delete_video(session_id)

        if output_path:
            # delete file from outputs folder
            if os.path.exists(output_path):
                os.remove(output_path)

            return jsonify({"message": "Deleted successfully"})
        else:
            return jsonify({"error": "Not found"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500
    


@app.route('/video/<session_id>')
def stream_video(session_id):
    from database import get_video_by_session

    video = get_video_by_session(session_id)

    if not video:
        return "Not found", 404

    path = video[1]

    print("Serving:", path)  # DEBUG

    if not os.path.exists(path):
        return "File missing", 404

    return send_file(path, mimetype='video/mp4', conditional=True)

# -----------------------------
# PROCESS VIDEOS
# -----------------------------
@app.route('/process', methods=['POST'])
def upload_videos():
    try:
        if 'videos' not in request.files:
            return jsonify({'error': 'No videos provided'}), 400

        files = request.files.getlist('videos')

        if len(files) < 2:
            return jsonify({'error': 'Upload at least 2 videos'}), 400

        # -----------------------------
        # HASH CHECK
        # -----------------------------
        video_hash = generate_hash(files)

        existing = check_video_exists(video_hash)

        if existing:
            session_id, output_path = existing

            return jsonify({
                "status": "exists",
                "session_id": session_id,
                "message": "Already Processed"
            })

        # -----------------------------
        # NEW SESSION
        # -----------------------------
        session_id = generate_session_id()
        session_folder = os.path.join(app.config['UPLOAD_FOLDER'], session_id)
        os.makedirs(session_folder, exist_ok=True)

        video_paths = []
        original_filenames = []

        # -----------------------------
        # SAVE FILES
        # -----------------------------
        for idx, file in enumerate(files):

            if file and allowed_file(file.filename):

                filename = secure_filename(file.filename)
                ext = filename.split('.')[-1]

                file_path = os.path.join(session_folder, f"video_{idx}.{ext}")
                file.save(file_path)

                # ✅ VALIDATION
                if not os.path.exists(file_path) or os.path.getsize(file_path) < 1000:
                    print("Skipping corrupted file:", filename)
                    continue

                print("Saved:", file_path, "Size:", os.path.getsize(file_path))

                video_paths.append(file_path)
                original_filenames.append(filename)

        # ✅ FINAL CHECK
        if len(video_paths) < 2:
            return jsonify({'error': 'Not enough valid videos'}), 400

        # -----------------------------
        # ML PROCESS
        # -----------------------------
        predictor = AdjacencyPredictor()
        adjacency_matrix = predictor.predict_adjacency_matrix(video_paths)

        reconstructor = SequenceReconstructor(adjacency_matrix)
        # sequence, score = reconstructor.reconstruct()
        result = reconstructor .reconstruct()
        print("DEBUG RESULT:",result)
        sequence = result["sequence"]
        score = result["confidence"]
        adjacency_matrix = result["matrix"]

        ordered_paths = [video_paths[i] for i in sequence]

        output_path = os.path.join(
            app.config['OUTPUT_FOLDER'],
            f"{session_id}_merged.mp4"
        )

        # -----------------------------
        # MERGE VIDEOS
        # -----------------------------
        merge_videos(ordered_paths, output_path)

        # -----------------------------
        # SAVE TO DATABASE
        # -----------------------------
        print("Saving to DB:", video_hash, session_id, output_path)
        save_video(video_hash, session_id, output_path)

        # -----------------------------
        # STORE SESSION
        # -----------------------------
        sessions[session_id] = {
            'sequence': [int(i) for i in sequence],
            'adjacency_matrix': adjacency_matrix,
            'score': float(score),
            'original_filenames': original_filenames,
            'output_path': output_path
        }

        return jsonify({
            'session_id': session_id,
            'sequence': [int(i) for i in sequence],
            'score': float(score)
        })

    except Exception as e:
        print("ERROR:", str(e))
        return jsonify({'error': str(e)}), 500

# -----------------------------
# RESULT PAGE
# -----------------------------
@app.route('/result/<session_id>')
def result(session_id):
    if session_id not in sessions:
        return "Session not found", 404

    data = sessions[session_id]

    return render_template(
        'result.html',
        session_id=session_id,
        sequence=data['sequence'],
        adjacency_matrix=data['adjacency_matrix'],
        score=data['score']/100,  # because HTML multiplies *100
        original_filenames=data['original_filenames']
    )

# -----------------------------
# DOWNLOAD
# -----------------------------
@app.route('/download/<session_id>')
def download(session_id):
    video = get_video_by_session(session_id)

    if not video:
        return "Not found", 404

    path = video[1]  # output_path

    if not os.path.exists(path):
        return "File missing", 404

    return send_file(path, as_attachment=True, download_name="seqvision.mp4")



# -----------------------------
# RUN
# -----------------------------
if __name__ == '__main__':
    print("Server running at http://127.0.0.1:5000")
    app.run(debug=True) 