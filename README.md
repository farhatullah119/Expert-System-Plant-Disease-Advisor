<div align="center">

# Expert System: Plant Disease Advisor

**A rule-based expert system that diagnoses plant problems and explains its advice.**

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-none-2e8b57)
![Task](https://img.shields.io/badge/Task-48-14452f)

### [Live Demo](https://farhatullah119.github.io/Expert-System-Plant-Disease-Advisor/) · [PDF Report](report.pdf) · [Source Code](plant_advisor.py)

</div>

## Student information

| Detail | Information |
|---|---|
| Name | Farhat Ullah |
| Roll No | 48 |
| Department | Data Science |
| Semester | 5th |
| Task No | 48 |
| University | University of Malakand |
| Instructor | Eng. Saddam Hussain |

## Features

- Forward-chaining inference engine written in plain Python
- Explanation for every piece of advice
- Interactive web demo with ready-made test cases
- PDF report with rules, method, output and source code

## Knowledge base

| IF | THEN | Advice |
|---|---|---|
| yellow_leaves AND dry_soil | water_shortage | water the plant daily |
| yellow_leaves AND wet_soil | root_rot | reduce watering |
| brown_spots | fungal_infection | use fungicide |

## How it works

```mermaid
flowchart LR
    A[Symptoms] --> B[Inference engine]
    R[(Rules)] --> B
    B --> C[Conclusion]
    C --> D[Advice and explanation]
```

## Run it

```bash
git clone https://github.com/farhatullah119/Expert-System-Plant-Disease-Advisor.git
cd Expert-System-Plant-Disease-Advisor
python plant_advisor.py
```

## Output

The first two runs are the given test cases; the last two are my own.

```text
--- Given test cases ---
Symptoms: ['wet_soil', 'yellow_leaves']
 Because wet_soil and yellow_leaves -> root_rot -> advice: reduce watering
Symptoms: ['brown_spots', 'dry_soil', 'yellow_leaves']
 Because dry_soil and yellow_leaves -> water_shortage -> advice: water the plant daily
 Because brown_spots -> fungal_infection -> advice: use fungicide

--- My own test cases ---
Symptoms: ['brown_spots', 'wet_soil']
 Because brown_spots -> fungal_infection -> advice: use fungicide
Symptoms: ['yellow_leaves']
 No rule matched, so no advice can be given.
```

## Project files

| File | Purpose |
|---|---|
| `plant_advisor.py` | Rules and inference engine |
| `index.html` | Web demo |
| `report.pdf` | Project report |
| `output.txt`, `output.png` | Program output |

## Author

**Farhat Ullah** ([@farhatullah119](https://github.com/farhatullah119))
