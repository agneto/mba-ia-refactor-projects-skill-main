const User = require('../models/User');
const Course = require('../models/Course');
const Enrollment = require('../models/Enrollment');
const Payment = require('../models/Payment');
const AuditLog = require('../models/AuditLog');
const { hashPassword } = require('../utils/security');
const config = require('../config');

class CheckoutController {
    static async checkout(req, res) {
        const { usr: name, eml: email, pwd: password, c_id: courseId, card: creditCard } = req.body;

        if (!name || !email || !courseId || !creditCard) {
            return res.status(400).send("Bad Request");
        }

        try {
            const course = await Course.findById(courseId);
            if (!course) {
                return res.status(404).send("Curso não encontrado");
            }

            let user = await User.findByEmail(email);
            let userId;

            if (!user) {
                const hash = hashPassword(password || "123456");
                userId = await User.create(name, email, hash);
            } else {
                userId = user.id;
            }

            // Simulação de processamento de pagamento
            console.log(`Processando cartão ${creditCard} na chave ${config.paymentGatewayKey}`);
            const status = creditCard.startsWith("4") ? "PAID" : "DENIED";

            if (status === "DENIED") {
                return res.status(400).send("Pagamento recusado");
            }

            const enrollmentId = await Enrollment.create(userId, courseId);
            await Payment.create(enrollmentId, course.price, status);
            await AuditLog.log(`Checkout curso ${courseId} por ${userId}`);

            res.status(200).json({ msg: "Sucesso", enrollment_id: enrollmentId });
        } catch (error) {
            console.error(error);
            res.status(500).send("Erro interno");
        }
    }
}

module.exports = CheckoutController;
