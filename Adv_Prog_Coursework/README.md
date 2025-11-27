# Advanced Programming Coursework - Student Outlier Detection Challenge

## Author and Project Information

**Project Creator**:Hieu Nguyen

**Role**: The Rogue Student - Outlier Detection - Identify the student whose result doesn’t fit the pattern between studytime and grades.

### Technical Stack:
Python, pandas, numpy, HTML, CSS, JavaScript (Vanilla)


## Background

This project contains an interactive learning challenge in which one engages in statistical analysis for the purpose of discovering a “rogue student.” The system compiles a randomized dataset of 14-15 students who have different study times (1-4 hours/week) and a final grade within a 0 to 20 range. One student has an outlier grade, which is anomalously higher than the others who have the same study time, and the user must find the outlier.

## Challenge's Decription

### Data Generation Process:
1. **Random Sampling**: The generator randomly samples 14-15 students from `student-mat.csv`
2. **Grouping by Study Time**: Students are grouped by their `studytime` value (1 -4 hours/week)
3. **Z-Score Calculation**: For each study-time group with ≥3 students:
   ```
   z-score = |student_grade - group_mean| / group_standard_deviation
   ```
4. **Outlier Selection**: The student with the highest z-score (≥1.3) becomes the "rogue"

### Output Generation:
- **JSON Format** (`challenge.json`): Contains student data, correct answer, hint, and explanation
- **Markdown Format** (`challenge.md`): Text-based challenge description
- **HTML Format** (`challenge.html`): Interactive web interface for solving the challenge

## Project Files

### Core Python Scripts:
- **`challenge_generator.py`**: Main algorithm that:
  - Loads and processes `student-mat.csv`
  - Applies statistical analysis to find outliers
  - Generates `challenge.json` with anonymized student IDs (S001, S002, etc.)
  - Includes retry logic if initial sampling doesn't produce a clear outlier

- **`renderer.py`**: Converts JSON to user-facing formats:
  - Generates `challenge.md` (Markdown documentation)
  - Creates `challenge.html` (interactive web page with JavaScript for answer checking)

### Data Files:
- **`data/student-mat.csv`**: Source dataset containing Math student performance data
- **`challenge.json`**: Generated challenge data with:
  - Student table (ID, study time, grade)
  - Correct answer
  - Explanation of why the student is anomalous
  - Statistical metadata (correlation, z-scores)

### Output Files:
- **`challenge.md`**: Text version of the challenge
- **`challenge.html`**: Browser-based interactive challenge with:
  - Data table
  - Click-to-select functionality
  - Feedback on answer correctness
  - Visual styling (highlights correct/incorrect answers)

### Configuration:
- **`run_challenge.slurm`**: SLURM batch script for running on HPC clusters

## Challenge's Generator and Renderer

- Reads 'data/student-mat.csv'
- Randomly samples students and computes z-scores
- Creates `challenge.json` with the outlier challenge
- Reads `challenge.json`
- Generates `challenge.html` (interactive web page)
- Generates `challenge.md` (markdown documentation)

**User Experience:**
1. View the student data table
2. Analyze study times vs. grades
3. Click on a student row to select
4. Click "Submit Answer"
5. Receive instant feedback with explanation







