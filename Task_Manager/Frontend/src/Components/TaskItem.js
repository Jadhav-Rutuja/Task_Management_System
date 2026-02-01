import React from "react";
import API from "../api";
import "../App.css";

function TaskItem({ task, refreshTasks, onEdit }) {
    const handleDelete = async () => {
        if (!window.confirm("Are you sure you want to delete this task?")) {
            return;
        }
        
        try {
            const userId = localStorage.getItem("user_id");
            const taskId = task._id || task.id;
            await API.delete(`/tasks/${taskId}/`, {
                headers: {
                    'X-User-ID': userId
                }
            });
            alert("Task deleted successfully!");
            refreshTasks();
        } catch (err) {
            console.error(err);
            alert("Failed to delete task");
        }
    };

    return (
        <div className="task-item">
            <h3>{task.title} ({task.status})</h3>
            <p>{task.description}</p>
            <div className="task-actions">
                <button className="edit-btn" onClick={() => onEdit(task)}>Edit</button>
                <button className="delete-btn" onClick={handleDelete}>Delete</button>
            </div>
        </div>
    );
}

export default TaskItem;
