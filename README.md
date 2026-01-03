# Proactive Educational Tutoring Chatbot

## Overview
A graph-driven proactive framework for educational tutoring that implements two-sided conversations using three independent knowledge graphs.

## Architecture
This system implements the paper: "Chats Are Meant to Be Two-Sided: A Graph-Driven Proactive Framework for Educational Tutoring"

### Key Components
1. **Three Independent Graphs**:
   - **SKG (Student Knowledge Graph)**: Tracks concepts and mastery levels
   - **IBG (Interaction Behavior Graph)**: Records user actions and events
   - **PAG (Pedagogical Action Graph)**: Defines tutoring strategies

2. **Core Modules**:
   - `interaction.py`: Handles user queries and responses
   - `graph_updater.py`: Updates and maintains all graphs
   - `reasoning.py`: Performs state analysis and inference
   - `proactivity.py`: Evaluates thresholds for proactive actions
   - `action_selector.py`: Selects appropriate pedagogical actions
   - `response_generator.py`: Generates responses using LLM or templates

## Installation

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```python
from proactive_tutor.core.interaction import InteractionModule

# Initialize the tutoring system
tutor = InteractionModule()

# Process student query
response = tutor.process_query("Can you explain photosynthesis?")
print(response)
```

## Project Structure
```
proactive_tutor/
├── core/              # Core processing modules
├── graphs/            # Graph implementations (SKG, IBG, PAG)
├── data/              # Sample datasets
├── experiments/       # Evaluation pipelines
├── utils/             # Utilities (logging, etc.)
└── tests/             # Unit tests
```

## Design Principles
- ✅ Graphs are independent modules (swappable implementations)
- ✅ Proactivity logic is isolated and transparent
- ✅ LLM is isolated in response_generator.py (easy to replace)
- ✅ Reproducible experiments in experiments folder
- ✅ Each module is independently testable

## License
MIT
