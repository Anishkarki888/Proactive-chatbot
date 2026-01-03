"""
Example usage of the proactive tutoring system
Demonstrates the complete workflow
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from proactive_tutor.graphs.skg import StudentKnowledgeGraph
from proactive_tutor.graphs.ibg import InteractionBehaviorGraph
from proactive_tutor.graphs.pag import PedagogicalActionGraph
from proactive_tutor.core.graph_updater import GraphUpdater
from proactive_tutor.core.reasoning import ReasoningEngine
from proactive_tutor.core.proactivity import ProactivityTrigger
from proactive_tutor.core.action_selector import ActionSelector
from proactive_tutor.core.response_generator import ResponseGenerator
from proactive_tutor.data.sample_data import get_sample_concepts, get_sample_student_data
from proactive_tutor.utils.logger import setup_logger


def main():
    """
    Main example demonstrating the proactive tutoring workflow
    """
    # Setup logging
    logger = setup_logger("example", log_file="tutoring_session.log")
    logger.info("Starting proactive tutoring session")
    
    print("=" * 60)
    print("Proactive Educational Tutoring System - Example")
    print("=" * 60)
    
    # 1. Initialize all graphs
    print("\n1. Initializing knowledge graphs...")
    skg = StudentKnowledgeGraph()
    ibg = InteractionBehaviorGraph()
    pag = PedagogicalActionGraph()
    
    # Load sample concepts into SKG
    concepts = get_sample_concepts()
    for concept in concepts:
        skg.add_concept(
            concept["name"],
            prerequisites=concept.get("prerequisites", [])
        )
    print(f"   Loaded {len(concepts)} concepts into SKG")
    
    # 2. Initialize student
    student_data = get_sample_student_data()
    student_id = student_data["student_id"]
    print(f"\n2. Initializing student: {student_data['name']} ({student_id})")
    
    skg.initialize_student(student_id)
    
    # Set initial mastery levels
    for concept, mastery in student_data["initial_mastery"].items():
        skg.set_mastery_level(student_id, concept, mastery)
    
    # 3. Initialize core modules
    print("\n3. Initializing core modules...")
    graph_updater = GraphUpdater(skg=skg, ibg=ibg, pag=pag)
    reasoning_engine = ReasoningEngine(skg=skg, ibg=ibg, pag=pag)
    proactivity_trigger = ProactivityTrigger()
    action_selector = ActionSelector(pag=pag)
    response_generator = ResponseGenerator(mode="template")
    
    # 4. Simulate a tutoring session
    print("\n4. Starting tutoring session...")
    print("-" * 60)
    
    # Student asks a question
    student_query = "I'm having trouble understanding photosynthesis"
    print(f"\nStudent: {student_query}")
    
    # Log interaction
    ibg.add_interaction(
        student_id,
        "asked_question",
        context={"query": student_query, "topic": "photosynthesis"}
    )
    
    # Update graphs
    graph_updater.update_from_interaction({
        "student_id": student_id,
        "query": student_query,
        "concepts": ["photosynthesis"]
    })
    
    # Analyze student state
    student_state = reasoning_engine.analyze_student_state(student_id)
    print(f"\nStudent State Analysis:")
    print(f"  Average Mastery: {student_state['knowledge_state'].get('average_mastery', 0):.2f}")
    print(f"  Engagement: {student_state['engagement_state'].get('engagement_level', 'unknown')}")
    
    # Check for proactive trigger
    trigger_result = proactivity_trigger.should_trigger_proactive_action(student_state)
    
    if trigger_result["should_trigger"]:
        print(f"\n🤖 Proactive Trigger Activated!")
        print(f"  Type: {trigger_result['trigger_type']}")
        print(f"  Reason: {trigger_result['reason']}")
        print(f"  Confidence: {trigger_result['confidence']:.2f}")
        
        # Select appropriate action
        action = action_selector.select_action(student_state, trigger_result)
        
        if action:
            print(f"\n📋 Selected Action: {action.action_id}")
            print(f"  Description: {action.description}")
            
            # Generate response
            context = {
                "concept": "photosynthesis",
                "explanation": "the process by which plants convert light energy into chemical energy",
                "current_topic": "photosynthesis",
                "suggested_topic": "cell_structure"
            }
            
            response = response_generator.generate_response(action, context)
            print(f"\n💬 Tutor Response:")
            print(f"  {response}")
            
            # Record action usage
            pag.record_action_usage(action.action_id, effectiveness=0.8)
    else:
        print("\nNo proactive intervention needed at this time.")
    
    # 5. Show session summary
    print("\n" + "=" * 60)
    print("Session Summary")
    print("=" * 60)
    
    # Get weak and mastered concepts
    weak_concepts = skg.get_weak_concepts(student_id)
    mastered_concepts = skg.get_mastered_concepts(student_id)
    
    print(f"\nWeak Concepts ({len(weak_concepts)}):")
    for concept in weak_concepts[:5]:  # Show top 5
        mastery = skg.get_mastery_level(student_id, concept)
        print(f"  - {concept}: {mastery:.2f}")
    
    print(f"\nMastered Concepts ({len(mastered_concepts)}):")
    for concept in mastered_concepts[:5]:  # Show top 5
        mastery = skg.get_mastery_level(student_id, concept)
        print(f"  - {concept}: {mastery:.2f}")
    
    # Get recommended next topics
    next_topics = skg.get_next_concepts(student_id)
    print(f"\nRecommended Next Topics:")
    for topic in next_topics[:3]:
        print(f"  - {topic}")
    
    # Interaction statistics
    interaction_history = ibg.get_interaction_history(student_id)
    print(f"\nTotal Interactions: {len(interaction_history)}")
    
    print("\n" + "=" * 60)
    print("Session Complete!")
    print("=" * 60)
    
    logger.info("Tutoring session completed successfully")


if __name__ == "__main__":
    main()
