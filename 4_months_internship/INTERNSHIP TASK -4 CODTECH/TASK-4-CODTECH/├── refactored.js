const tasks = [];
const taskList = document.getElementById("list");

const addTask = (task) => {
    if (!task.trim()) return;
    tasks.push(task.trim());
    renderTasks();
};

const renderTasks = () => {
    taskList.innerHTML = tasks
        .map((task, index) => `<li onclick="removeTask(${index})">${task}</li>`)
        .join("");
};

const removeTask = (index) => {
    tasks.splice(index, 1);
    renderTasks();
};
