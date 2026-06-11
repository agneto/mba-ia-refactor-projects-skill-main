const express = require('express');
const config = require('./config');
const { initDb } = require('./config/database');
const routes = require('./routes');

const app = express();

app.use(express.json());
app.use(routes);

async function startServer() {
    try {
        await initDb();
        console.log("Banco de dados inicializado.");
        
        app.listen(config.port, () => {
            console.log(`Frankenstein LMS rodando na porta ${config.port}...`);
        });
    } catch (error) {
        console.error("Falha ao iniciar servidor:", error);
    }
}

startServer();
