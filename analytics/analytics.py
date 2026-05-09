import pandas as pd
import numpy as np
from models.task_model import get_all_tasks


def get_analytics(user_id):
    tasks = get_all_tasks(user_id)

    if not tasks:
        return {
            "total_tasks": 0,
            "completed_tasks": 0,
            "pending_tasks": 0,
            "in_progress_tasks": 0,
            "completion_percentage": 0.0,
            "priority_breakdown": {"low": 0, "medium": 0, "high": 0}
        }

    df = pd.DataFrame(tasks)

    total         = int(np.int64(len(df)))
    completed     = int(np.int64((df['status'] == 'completed').sum()))
    pending       = int(np.int64((df['status'] == 'pending').sum()))
    in_progress   = int(np.int64((df['status'] == 'in_progress').sum()))
    completion_pct = round(float(np.float64(completed / total * 100)), 2) if total > 0 else 0.0

    priority_counts = df['priority'].value_counts().to_dict()
    priority_breakdown = {
        "low":    int(priority_counts.get('low', 0)),
        "medium": int(priority_counts.get('medium', 0)),
        "high":   int(priority_counts.get('high', 0))
    }

    return {
        "total_tasks":         total,
        "completed_tasks":     completed,
        "pending_tasks":       pending,
        "in_progress_tasks":   in_progress,
        "completion_percentage": completion_pct,
        "priority_breakdown":  priority_breakdown
    }