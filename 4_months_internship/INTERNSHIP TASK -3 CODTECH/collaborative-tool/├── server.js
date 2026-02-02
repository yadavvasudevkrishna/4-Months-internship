const WebSocket = require("ws");

const wss = new WebSocket.Server({ port: 8080 });
let sharedText = "";

wss.on("connection", (ws) => {
    ws.send(sharedText);

    ws.on("message", (message) => {
        sharedText = message.toString();
        wss.clients.forEach((client) => {
            if (client.readyState === WebSocket.OPEN) {
                client.send(sharedText);
            }
        });
    });
});

console.log("Server running on ws://localhost:8080");
