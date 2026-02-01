import React, { useState } from "react";
import API from "../api";
import "../App.css";

function EditTask({ task, refreshTasks, closeForm }) {
    const [title, setTitle] = useState(task.title);
    const [description, setDescription] = useState(task.description);
    const [status, setStatus] = useState(task.status);
    const [error, setError] = useState("");

    const handleSubmit = async (e) => {
        e.preventDefault();
        setError("");
        try {
            const userId = localStorage.getItem("user_id");
            const taskId = task._id || task.id;
            const response = await API.put(`/tasks/${taskId}/`, { 
                user_id: userId,
                title, 
                description, 
                status 
            });
            alert("Task updated successfully!");
            refreshTasks(); 
            closeForm();
        } catch (err) {
            console.error(err);
            const errorMsg = err.response?.data?.error || JSON.stringify(err.response?.data) || "Failed to update task";
            setError(errorMsg);
            alert(`Error: ${errorMsg}`);
        }
    };

    return (
        <form onSubmit={handleSubmit} className="task-form">
            <h3>Edit Task</h3>
            {error && <div className="error-message">{error}</div>}
            <input className="form-in"
                placeholder="Title"
                value={title}
                onChange={e => setTitle(e.target.value)}
                required
            />
            <textarea className="form-desc"
                placeholder="Description"
                value={description}
                onChange={e => setDescription(e.target.value)}
                required
                rows="4"
            ></textarea>
            <select className="form-status"
                value={status}
                onChange={e => setStatus(e.target.value)}
                required
            >
                <option value="Pending">Pending</option>
                <option value="In Progress">In Progress</option>
                <option value="Completed">Completed</option>
            </select>
            <div className="button-group">
                <button type="submit">Save</button>
                <button type="button" onClick={closeForm} style={{ marginLeft: "10px" }}>Cancel</button>
            </div>
        </form>
    );
}

export default EditTask;
