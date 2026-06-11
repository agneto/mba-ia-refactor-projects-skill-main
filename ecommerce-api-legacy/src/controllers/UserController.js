const User = require('../models/User');

class UserController {
    static async delete(req, res) {
        const { id } = req.params;
        try {
            await User.delete(id);
            res.send("Usuário deletado, mas as matrículas e pagamentos ficaram sujos no banco.");
        } catch (error) {
            console.error(error);
            res.status(500).send("Erro ao deletar usuário");
        }
    }
}

module.exports = UserController;
