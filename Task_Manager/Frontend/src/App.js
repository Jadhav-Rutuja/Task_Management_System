import React, { useState, useEffect } from "react";
import Login from "./Components/Login";
import Register from "./Components/Register";
import AddTask from "./Components/AddTask";
import EditTask from "./Components/EditTask";
import TaskList from "./Components/TaskList";
import API from "./api";
import "./App.css";

function App() {
  const [userLoggedIn, setUserLoggedIn] = useState(false);
  const [view, setView] = useState("list");
  const [tasks, setTasks] = useState([]);
  const [taskToEdit, setTaskToEdit] = useState(null);
  const [authView, setAuthView] = useState("register");

  const fetchTasks = async () => {
    try {
      const userId = localStorage.getItem("user_id");
      if (!userId) return;
      
      const res = await API.get("/tasks/", {
        headers: {
          'X-User-ID': userId
        }
      });
      setTasks(res.data);
    } catch (err) {
      console.error(err);
    }
  };

  useEffect(() => {
    const userId = localStorage.getItem("user_id");
    const username = localStorage.getItem("username");
    
    if (userId && username) {
      setUserLoggedIn(true);
      fetchTasks();
    }
  }, []);

  const handleFormClose = () => {
    fetchTasks();
    setView("list");
    setTaskToEdit(null);
  };

  // Authentication
  if (!userLoggedIn) {
    return (
      <div className="auth-container">
        {authView === "register" ? (
          <>
          <h1>Task Manager</h1>
            <Register onRegister={() => setAuthView("login")} />
            <p>
              Already have an account?{" "}
              <button
                className="switch-btn"
                onClick={() => setAuthView("login")}
              >
                Login
              </button>
            </p>
          </>
        ) : (
          <>
          <h1>Task Manager</h1>
            <Login
              onLogin={() => {
                setUserLoggedIn(true);
                fetchTasks();
              }}
            />
            <p>
              Don't have an account?{" "}
              <button
                className="switch-btn"
                onClick={() => setAuthView("register")}
              >
                Register
              </button>
            </p>
          </>
        )}
      </div>
    );
  }

  // Home
  const username = localStorage.getItem("username");
  
  return (
    <div className="app">
      <header className="app-header">
        <h1>Task Manager</h1>
        <div className="header-content">
          <span className="user-info">Welcome, {username}!</span>
          {view === "list" && (
            <button onClick={() => setView("add")}>Add Task</button>
          )}
          
          <button
            className="logout-btn"
            onClick={() => {
              localStorage.removeItem("user_id");
              localStorage.removeItem("username");
              setUserLoggedIn(false);
              setView("list");
              setTasks([]);
            }}
          >
            Logout
          </button>
        </div>
      </header>

      {view === "add" && (
        <AddTask refreshTasks={fetchTasks} closeForm={handleFormClose} />
      )}
      {view === "edit" && taskToEdit && (
        <EditTask
          task={taskToEdit}
          refreshTasks={fetchTasks}
          closeForm={handleFormClose}
        />
      )}
      {view === "list" && (
        <TaskList
          tasks={tasks}
          refreshTasks={fetchTasks}
          onEdit={(task) => {
            setTaskToEdit(task);
            setView("edit");
          }}
        />
      )}
    </div>
  );
}

export default App;
