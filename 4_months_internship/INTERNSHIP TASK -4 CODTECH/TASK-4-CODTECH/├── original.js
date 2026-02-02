var tasks = [];

function addTask(task) {
    if (task != "") {
        tasks.push(task);
        showTasks();
    }
}

function showTasks() {
    var list = document.getElementById("list");
    list.innerHTML = "";
    for (var i = 0; i < tasks.length; i++) {
        list.innerHTML += "<li>" + tasks[i] + "</li>";
    }
}

function deleteTask(index) {
    tasks.splice(index, 1);
    showTasks();
}
