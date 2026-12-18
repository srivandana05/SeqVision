# SeqVision – Intelligent Video Fragment Sequence Reconstruction

## 1. Project Overview

**SeqVision** is an intelligent video reconstruction system that restores the chronological order of video fragments uploaded in an unordered sequence.

When a video is divided into multiple fragments and their original order is lost, SeqVision analyzes the visual continuity between fragments, calculates transition similarity scores, and reconstructs the most suitable sequence.

The system generates a reconstructed video that users can preview and download.

## 2. Problem Statement

When a video is split into multiple fragments, the original chronological order may be lost. Manually identifying the correct sequence can be time-consuming and difficult.

SeqVision addresses this problem by analyzing relationships between video fragments and automatically predicting their chronological order.

## 3. Key Features

- Upload multiple unordered video fragments.
- Extract and analyze video frames.
- Compare visual continuity between fragments.
- Calculate pairwise transition similarity using SSIM.
- Generate a Fragment Transition Matrix.
- Reconstruct the chronological sequence using a graph-based approach.
- Calculate and display a reconstruction confidence score.
- Merge the fragments into a reconstructed video.
- Download the final reconstructed video.

## 4. Technologies Used

| Technology   | Purpose                                        |
| ------------ | ---------------------------------------------- |
| Python       | Core programming and backend logic             |
| Flask        | Web application and backend integration        |
| OpenCV       | Video processing and frame extraction          |
| NumPy        | Numerical computations and matrix operations   |
| Scikit-learn | Machine-learning-related processing            |
| SSIM         | Measuring structural similarity between frames |
| FFmpeg       | Video merging, encoding and audio processing   |
| SQLite       | Database management                            |
| HTML         | Structuring web pages                          |
| CSS          | User interface and styling                     |
| JavaScript   | Frontend interactions                          |

## 5. System Architecture

The project follows a pipeline-based architecture.

1. **Video Upload:** Users upload multiple video fragments through the web interface.
2. **Preprocessing:** The backend receives and prepares the uploaded videos for analysis.
3. **Frame Extraction:** OpenCV extracts relevant frames from each fragment.
4. **Similarity Analysis:** SSIM compares frames from different fragments to estimate visual continuity.
5. **Transition Matrix:** Pairwise transition scores are organized into a matrix.
6. **Sequence Reconstruction:** A graph-based reconstruction approach and greedy path selection determine the predicted order.
7. **Confidence Calculation:** The system calculates a score based on the selected transitions.
8. **Video Merging:** FFmpeg combines the fragments in the reconstructed order.
9. **Results:** The application displays the reconstructed sequence, transition matrix and confidence score, with an option to download the output.

## 6. Understanding the Fragment Transition Matrix

The Fragment Transition Matrix represents the relationship between every pair of video fragments.

For example, consider four fragments:

- F1
- F2
- F3
- F4

Each matrix cell represents the transition score from one fragment to another.

| From / To |   F1 |   F2 |   F3 |   F4 |
| --------- | ---: | ---: | ---: | ---: |
| F1        |    – | 0.94 | 0.95 | 0.93 |
| F2        | 0.98 |    – | 0.92 | 0.95 |
| F3        | 0.94 | 0.99 |    – | 0.95 |
| F4        | 0.92 | 0.96 | 1.00 |    – |

**How to interpret it:**

- Rows represent the starting fragments.
- Columns represent the possible next fragments.
- Higher values indicate stronger estimated visual continuity.
- Diagonal values are excluded because a fragment should not transition into itself.

The reconstruction algorithm uses these transition scores to identify a suitable sequence.

## 7. SSIM – Structural Similarity Index Measure

SSIM is used to measure the structural similarity between two image frames.

It compares three major properties:

1. **Luminance:** Compares brightness.
2. **Contrast:** Compares intensity variations.
3. **Structure:** Compares structural patterns between images.

The SSIM formula is:

SSIM(x,y) = ((2μxμy + C1)(2σxy + C2)) / ((μx² + μy² + C1)(σx² + σy² + C2))

Where:

- μx and μy represent mean intensity.
- σx² and σy² represent variance.
- σxy represents covariance.
- C1 and C2 are stability constants.

SSIM values closer to 1 indicate greater structural similarity.

In SeqVision, SSIM helps estimate whether frames from two different fragments have visual continuity.

## 8. Sequence Reconstruction Algorithm

SeqVision uses a graph-based sequence reconstruction approach.

- Each video fragment is represented as a node.
- Transition scores represent the relationships between nodes.
- The transition matrix provides the scores used to identify possible connections.
- A greedy reconstruction strategy selects suitable next fragments based on transition scores.
- Local swap refinement can improve the initially predicted sequence.

The objective is to construct a chronological sequence with strong transition continuity.

## 9. Reconstruction Confidence Score

The reconstruction confidence score represents the average transition confidence across consecutive fragments in the predicted sequence.

It helps users understand how strongly the selected fragments are connected according to the calculated transition scores.

A higher score indicates stronger estimated continuity between consecutive fragments.

**Note:** This is an algorithm-derived confidence measure, not a guarantee that the reconstructed sequence is objectively correct.

## 10. Backend and Database

**Flask Backend**

Flask connects the frontend with the Python processing modules. It handles video uploads, initiates reconstruction, manages processing and returns the results.

**SQLite Database**

SQLite is used as the database component of the application.

**FFmpeg**

FFmpeg handles the final video concatenation and encoding to produce the downloadable reconstructed video.

## 11. Installation and Execution

### Prerequisites

- Python 3.x
- FFmpeg
- Visual Studio Code or another Python IDE

### Step 1: Clone the repository

```bash
git clone https://github.com/srivandana05/SeqVision.git
```

### Step 2: Navigate to the project directory

```bash
cd SeqVision
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install dependencies

If your repository contains a requirements.txt file:

```bash
pip install -r requirements.txt
```

### Step 5: Configure FFmpeg

Install FFmpeg and add its `bin` directory to the Windows PATH environment variable.

Verify the installation:

```bash
ffmpeg -version
```

### Step 6: Run the application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

## 12. Expected Output

After successful reconstruction, SeqVision displays:

- Predicted chronological fragment order.
- Fragment Transition Matrix.
- Reconstruction Confidence Score.
- Download option for the reconstructed video.
- Option to start a new analysis.

## 13. Project Objective

The primary objective of SeqVision is to automate video fragment ordering through visual similarity analysis and sequence reconstruction, reducing the need for manual video arrangement.

## 14. Future Enhancements

- Improve transition prediction accuracy.
- Enhance handling of different video resolutions and frame rates.
- Improve audio synchronization during merging.
- Optimize reconstruction performance for larger numbers of fragments.
- Introduce more advanced temporal analysis techniques.

## 15. Acknowledgement

SeqVision is a team-based academic project developed to explore video processing, similarity analysis, machine learning techniques and automated sequence reconstruction.
