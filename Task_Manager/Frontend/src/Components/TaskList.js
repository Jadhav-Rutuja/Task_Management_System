import React from "react";
import TaskItem from "./TaskItem";
import "../App.css";

function TaskList({ tasks, refreshTasks, onEdit }) {
    return (
        <div className="task-list">
            {tasks.length === 0 ? (
                <p>No tasks found</p>
            ) : (
                tasks.map(task => (
                    <TaskItem
                        key={task.id || task._id}
                        task={task}
                        refreshTasks={refreshTasks}
                        onEdit={onEdit}
                    />
                ))
            )}
        </div>
    );
}

export default TaskList;
