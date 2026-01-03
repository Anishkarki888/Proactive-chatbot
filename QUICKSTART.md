# Quick Start Guide

## Installation

1. **Create a virtual environment** (recommended):
   ```bash
   cd "proactive chatbot"
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Example

After installing dependencies, run the example:

```bash
python3 example_usage.py
```

This will demonstrate:
- Initializing all three graphs (SKG, IBG, PAG)
- Loading sample biology concepts
- Simulating a student interaction
- Triggering proactive interventions
- Generating appropriate responses

## Running Tests

To run the unit tests:

```bash
# Run all tests
pytest proactive_tutor/tests/ -v

# Run specific test file
pytest proactive_tutor/tests/test_graphs.py -v

# Run with coverage
pytest proactive_tutor/tests/ --cov=proactive_tutor --cov-report=html
```

## Project Structure Overview

```
proactive_tutor/
├── core/              # Core processing modules
│   ├── interaction.py        # User interaction handling
│   ├── graph_updater.py      # Graph maintenance
│   ├── reasoning.py          # State analysis & inference
│   ├── proactivity.py        # Trigger management
│   ├── action_selector.py    # Action selection
│   └── response_generator.py # Response generation
│
├── graphs/            # Independent graph modules
│   ├── skg.py        # Student Knowledge Graph
│   ├── ibg.py        # Interaction Behavior Graph
│   └── pag.py        # Pedagogical Action Graph
│
├── data/              # Sample datasets
│   └── sample_data.py
│
├── experiments/       # Evaluation pipelines
│   └── run_experiment.py
│
├── utils/             # Utilities
│   └── logger.py
│
└── tests/             # Unit tests
    ├── test_graphs.py
    ├── test_proactivity.py
    └── test_action_selector.py
```

## Basic Usage

```python
from proactive_tutor.graphs.skg import StudentKnowledgeGraph
from proactive_tutor.graphs.ibg import InteractionBehaviorGraph
from proactive_tutor.graphs.pag import PedagogicalActionGraph
from proactive_tutor.core.proactivity import ProactivityTrigger
from proactive_tutor.core.action_selector import ActionSelector
from proactive_tutor.core.response_generator import ResponseGenerator

# Initialize graphs
skg = StudentKnowledgeGraph()
ibg = InteractionBehaviorGraph()
pag = PedagogicalActionGraph()

# Initialize student
skg.add_concept("photosynthesis", prerequisites=["cell_structure"])
skg.initialize_student("student_001")

# Track interaction
ibg.add_interaction("student_001", "asked_question")

# Check for proactive trigger
trigger = ProactivityTrigger()
student_state = {
    "knowledge_state": {"average_mastery": 0.3},
    "engagement_state": {"engagement_level": "low"}
}

result = trigger.should_trigger_proactive_action(student_state)

if result["should_trigger"]:
    # Select action
    selector = ActionSelector(pag)
    action = selector.select_action(student_state, result)
    
    # Generate response
    generator = ResponseGenerator(mode="template")
    response = generator.generate_response(action, {"concept": "photosynthesis"})
    print(response)
```

## Next Steps

1. **Customize the graphs**: Modify `skg.py`, `ibg.py`, `pag.py` to fit your domain
2. **Add your concepts**: Update `sample_data.py` with your subject matter
3. **Tune thresholds**: Adjust proactivity thresholds in `proactivity.py`
4. **Integrate LLM**: Set up OpenAI API key and use `mode="llm"` in ResponseGenerator
5. **Run experiments**: Use `run_experiment.py` to evaluate effectiveness

## Configuration

### Using LLM for Response Generation

1. Set your OpenAI API key:
   ```bash
   export OPENAI_API_KEY="your-api-key-here"
   ```

2. Use LLM mode:
   ```python
   generator = ResponseGenerator(mode="llm")
   ```

### Adjusting Proactivity Thresholds

```python
trigger = ProactivityTrigger()
trigger.update_thresholds({
    "mastery_threshold_low": 0.4,
    "engagement_threshold_low": 0.3
})
```

## Troubleshooting

**ModuleNotFoundError**: Make sure you've installed dependencies:
```bash
pip install -r requirements.txt
```

**Import errors**: Ensure you're running from the project root directory.

**Test failures**: Some tests require networkx and other dependencies to be installed.
