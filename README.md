# Engineering Technical Assessment

Welcome to the technical assessment! This repository contains hands-on coding challenges designed to evaluate your problem-solving skills, code quality, and approach to working with modern tools.

There are no strict time limits or trick questions—we want to see how you structure your code, handle edge cases, and approach tasks you may need to research.

---

## Repository Structure

```
.
├── README.md
├── sample-dedupe/
│ ├── README.md           # Task description & requirements
│ ├── CATI_scrubbed.csv   # Target CATI study dataset
│ └── TTW_scrubbed.csv    # Reference TTW study dataset
└── react-docker/
└── README.md             # Task description & containerization requirements
```

---

## Submission Instructions

Please use a standard GitHub fork and Pull Request workflow to submit your solutions:

1. **Fork this Repository:** Click the **Fork** button in the top right corner of this page to create a copy under your personal GitHub account.
2. **Clone your Fork:** Clone your forked repository to your local machine:

```bash
git clone https://github.com/YOUR_USERNAME/interview-code-assessment.git
cd interview-code-assessment
```

3. **Create a Feature Branch:** Create a branch for your work:

```bash
git checkout -b feature/interview-solutions
```

4. **Complete the Tasks:** Work through the instructions provided in:

- `sample-dedupe/README.md`
- `react-docker/README.md`

5. **Commit and Push:** Commit your progress with clear, descriptive commit messages and push to your fork:

```bash
git add .
git commit -m "feat: Complete problem 1 dedupe script and problem 2 docker setup"
git push origin feature/interview-solutions
```

_Note: At Venture Data, we like to use [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/). Please apply this to your commits._

6. **Open a Pull Request (PR):** Navigate to the original repository on GitHub and open a Pull Request from your branch.

---

## Overview of Challenges

### [Problem 1: Sample Deduplication (Python)](./sample-dedupe/)

- **Goal:** Write a Python script to filter out duplicate contact records between two survey studies (CATI phone survey vs. Text-to-Web survey).
- **Focus Areas:** Data manipulation (e.g., standard library, `pandas`, `duckdb`), dataset comparison, performance, and clean logging/output.

### [Problem 2: React Application & Containerization (React + Docker)](./react-docker/)

- **Goal:** Create a simple React web application using modern functional components and hooks (e.g., Tic-Tac-Toe or a simple interactive app), containerize it using Docker, and make the image available for review.
- **Focus Areas:** Modern React practices (JSX, Hooks/State), `Dockerfile` setup, self-documentation, and learning new tools.

---

## Questions or Issues?

If you have any questions or encounter issues accessing the datasets, feel free to reach out to the team member who sent you this assessment link. Good luck!
