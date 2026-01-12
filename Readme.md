## Overview

This repository documents a comprehensive solution to the **Data Treasure Hunt**, a sophisticated 20-step technical challenge designed to develop and demonstrate proficiency in data engineering, digital forensics, and software development. Each step represents a distinct technical challenge that progressively builds expertise across multiple domains including data format analysis, encoding schemes, HTTP protocol manipulation, and programmatic problem-solving.

The repository provides complete documentation, executable code, and visual evidence for each challenge, serving both as a learning resource and as a demonstration of systematic technical problem-solving methodology.

---

## Key Achievements

- Successfully completed all 20 progressive challenges
- Mastered authentication and content negotiation techniques
- Analyzed and extracted multiple file formats and encodings
- Applied digital forensics methods for file identification
- Developed automated solutions using Python and Bash
- Documented comprehensive methodology and results

---

## Repository Structure

```
Data-Treasure-Hunt/
│
├── Step_01/
│   ├── README.md           # Challenge description and solution methodology
│   ├── code/               # Implementation scripts and utilities
│   ├── screenshots/        # Visual documentation of process and results
│   └── data/              # Generated or downloaded data files (where applicable)
├── ...
│
├── Step_20/
│   ├── README.md
│   ├── code/
│   ├── screenshots/
│   └── data/
│
├── screenshots/            # Global screenshots and summary visualizations
├── requirements.txt        # Python dependencies
├── LICENSE.md             # License information
└── README.md              # This file
```

### Directory Conventions

Each step folder follows a consistent structure:

- **`README.md`**: Detailed challenge description, solution approach, and key learnings
- **`code/`**: All scripts, utilities, and executables used to solve the challenge
- **`screenshots/`**: Visual evidence of the solution process and verification
- **`data/`**: Input files, intermediate outputs, and final results (where size permits)

---

## Getting Started

### Prerequisites

Ensure you have the following installed on your system:

- **Python**: Version 3.8 or higher
- **pip**: Python package manager
- **curl**: Command-line HTTP client (usually pre-installed)
- **Git**: Version control system

### 2. Understanding Each Challenge

Each step's `README.md` contains:

- **Challenge Objective**: What needs to be accomplished
- **Hints Provided**: Clues given during the treasure hunt
- **Solution Methodology**: Step-by-step approach taken
- **Technical Concepts**: Key learnings and techniques applied
- **Reproduction Steps**: Instructions to recreate the solution
- **Verification**: How to confirm correct results

### 3. Running the Code

```bash
# Navigate to the code directory
cd Step_XX/code/

# Make scripts executable (if needed)
chmod +x *.sh *.py

# Run the solution script
python3 solve_step.py

# Or for bash scripts
./solve_step.sh
```

### 4. Viewing Documentation

#### Screenshots
Each `screenshots/` folder contains:
- HTTP request/response headers
- File analysis outputs
- Extraction and transformation processes
- Final results and verification codes

#### Data Files
- Sample inputs and test cases
- Intermediary processing outputs
- Final results and extracted content

> **Note**: Large binary files (>10MB) are excluded from version control. Refer to individual step READMEs for file generation instructions.

### 5. Verification

Each step includes validation methods:

```bash
# Verify solution output
python3 verify_solution.py

# Check hash/checksum
sha256sum output_file
```

---

### Step Highlights

- **Step 1-2**: Introduction to IANA link relations and HTML meta tags
- **Step 3-4**: HTTP Link headers and media type negotiation
- **Step 5**: ZIP file identification using magic numbers
- **Step 6+**: Progressive challenges building on previous concepts
- **Step 20**: Culmination requiring integration of all learned skills

---

## Completion Certificate

Upon successful completion of all 20 steps, the following verification was obtained:

```
═══════════════════════════════════════════════════════════════════
                 TREASURE HUNT COMPLETION CERTIFICATE
═══════════════════════════════════════════════════════════════════

Participant: Kholoud Ibrahim
Institution: MINES Saint-Étienne
Course: ICM - Computer Science Major
        M1 Cyber Physical and Social Systems

Status: Data Treasure Hunt Completed Successfully ✓
Completion Date: January 14, 2026

Final Proof of Completion:
9c40ec273770bf2a84c91b8b46c0feee93225fd9d5b1afec13a7417e12dbc957

All 20 technical challenges have been successfully solved
and documented with complete methodology and verification.

═══════════════════════════════════════════════════════════════════
```

This SHA-256 proof code serves as cryptographic verification of complete and successful participation in the Data Treasure Hunt challenge.

---


[⬆ Back to Top](#data-treasure-hunt-repository)

</div>
