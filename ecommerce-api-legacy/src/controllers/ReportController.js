const Report = require('../models/Report');

class ReportController {
    static async getFinancialReport(req, res) {
        try {
            const report = await Report.getFinancialReport();
            res.json(report);
        } catch (error) {
            console.error(error);
            res.status(500).send("Erro ao gerar relatório");
        }
    }
}

module.exports = ReportController;
