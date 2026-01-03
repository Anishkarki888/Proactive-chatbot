"""
Experiment runner for baselines, metrics, and evaluation
Provides reproducible evaluation pipelines
"""

from typing import Dict, List, Any
import time
from datetime import datetime


def run_baseline_experiment(config: Dict[str, Any]) -> Dict[str, Any]:
    """
    Run baseline experiment comparing reactive vs proactive tutoring
    
    Args:
        config: Experiment configuration
            - num_students: Number of students to simulate
            - num_interactions: Number of interactions per student
            - proactive_enabled: Whether to enable proactive features
            
    Returns:
        Experiment results dictionary
    """
    print(f"Running baseline experiment: {config.get('name', 'unnamed')}")
    print(f"Proactive mode: {config.get('proactive_enabled', False)}")
    
    results = {
        "config": config,
        "timestamp": datetime.now().isoformat(),
        "metrics": {},
        "student_results": []
    }
    
    num_students = config.get("num_students", 10)
    num_interactions = config.get("num_interactions", 20)
    
    # Simulate student interactions
    for student_idx in range(num_students):
        student_id = f"student_{student_idx:03d}"
        
        student_result = simulate_student_session(
            student_id,
            num_interactions,
            proactive=config.get("proactive_enabled", False)
        )
        
        results["student_results"].append(student_result)
    
    # Calculate aggregate metrics
    results["metrics"] = calculate_metrics(results["student_results"])
    
    print(f"Experiment completed. Average mastery: {results['metrics']['avg_mastery']:.2f}")
    
    return results


def simulate_student_session(student_id: str, num_interactions: int, 
                            proactive: bool = False) -> Dict[str, Any]:
    """
    Simulate a student learning session
    
    Args:
        student_id: Student identifier
        num_interactions: Number of interactions
        proactive: Whether proactive features are enabled
        
    Returns:
        Session results
    """
    # Simple simulation
    session_result = {
        "student_id": student_id,
        "num_interactions": num_interactions,
        "proactive_enabled": proactive,
        "initial_mastery": 0.2,
        "final_mastery": 0.0,
        "engagement_score": 0.0,
        "proactive_interventions": 0
    }
    
    # Simulate mastery improvement
    # Proactive mode should lead to better outcomes
    base_improvement = 0.03 * num_interactions
    proactive_bonus = 0.15 if proactive else 0.0
    
    session_result["final_mastery"] = min(1.0, 
        session_result["initial_mastery"] + base_improvement + proactive_bonus
    )
    
    # Simulate engagement
    session_result["engagement_score"] = 0.7 if proactive else 0.5
    
    # Count proactive interventions
    if proactive:
        session_result["proactive_interventions"] = num_interactions // 5
    
    return session_result


def calculate_metrics(student_results: List[Dict[str, Any]]) -> Dict[str, float]:
    """
    Calculate aggregate metrics from student results
    
    Args:
        student_results: List of student session results
        
    Returns:
        Aggregate metrics
    """
    if not student_results:
        return {}
    
    total_students = len(student_results)
    
    metrics = {
        "avg_mastery": sum(r["final_mastery"] for r in student_results) / total_students,
        "avg_engagement": sum(r["engagement_score"] for r in student_results) / total_students,
        "avg_improvement": sum(
            r["final_mastery"] - r["initial_mastery"] 
            for r in student_results
        ) / total_students,
        "total_proactive_interventions": sum(
            r.get("proactive_interventions", 0) 
            for r in student_results
        )
    }
    
    return metrics


def evaluate_proactivity(trigger_log: List[Dict], interaction_log: List[Dict]) -> Dict[str, Any]:
    """
    Evaluate proactivity effectiveness
    
    Args:
        trigger_log: Log of proactive triggers
        interaction_log: Log of all interactions
        
    Returns:
        Evaluation metrics
    """
    evaluation = {
        "total_triggers": len(trigger_log),
        "total_interactions": len(interaction_log),
        "proactivity_rate": 0.0,
        "trigger_types": {},
        "avg_confidence": 0.0
    }
    
    if len(interaction_log) > 0:
        evaluation["proactivity_rate"] = len(trigger_log) / len(interaction_log)
    
    # Count trigger types
    for trigger in trigger_log:
        trigger_type = trigger.get("trigger", {}).get("trigger_type", "unknown")
        evaluation["trigger_types"][trigger_type] = \
            evaluation["trigger_types"].get(trigger_type, 0) + 1
    
    # Calculate average confidence
    if trigger_log:
        confidences = [
            t.get("trigger", {}).get("confidence", 0.0) 
            for t in trigger_log
        ]
        evaluation["avg_confidence"] = sum(confidences) / len(confidences)
    
    return evaluation


def compare_experiments(baseline_results: Dict, proactive_results: Dict) -> Dict[str, Any]:
    """
    Compare baseline and proactive experiment results
    
    Args:
        baseline_results: Results from baseline (reactive) experiment
        proactive_results: Results from proactive experiment
        
    Returns:
        Comparison metrics
    """
    comparison = {
        "mastery_improvement": 0.0,
        "engagement_improvement": 0.0,
        "learning_efficiency": 0.0
    }
    
    baseline_metrics = baseline_results.get("metrics", {})
    proactive_metrics = proactive_results.get("metrics", {})
    
    # Calculate improvements
    if baseline_metrics.get("avg_mastery", 0) > 0:
        comparison["mastery_improvement"] = (
            (proactive_metrics.get("avg_mastery", 0) - baseline_metrics.get("avg_mastery", 0))
            / baseline_metrics.get("avg_mastery", 1)
        )
    
    if baseline_metrics.get("avg_engagement", 0) > 0:
        comparison["engagement_improvement"] = (
            (proactive_metrics.get("avg_engagement", 0) - baseline_metrics.get("avg_engagement", 0))
            / baseline_metrics.get("avg_engagement", 1)
        )
    
    return comparison


if __name__ == "__main__":
    # Run sample experiment
    print("Running baseline (reactive) experiment...")
    baseline = run_baseline_experiment({
        "name": "baseline_reactive",
        "num_students": 5,
        "num_interactions": 20,
        "proactive_enabled": False
    })
    
    print("\nRunning proactive experiment...")
    proactive = run_baseline_experiment({
        "name": "proactive_enabled",
        "num_students": 5,
        "num_interactions": 20,
        "proactive_enabled": True
    })
    
    print("\nComparing results...")
    comparison = compare_experiments(baseline, proactive)
    print(f"Mastery improvement: {comparison['mastery_improvement']*100:.1f}%")
    print(f"Engagement improvement: {comparison['engagement_improvement']*100:.1f}%")
