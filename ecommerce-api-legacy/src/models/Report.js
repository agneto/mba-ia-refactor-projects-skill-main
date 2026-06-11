const { db } = require('../config/database');

class ReportModel {
    static getFinancialReport() {
        return new Promise((resolve, reject) => {
            const query = `
                SELECT 
                    c.id as course_id,
                    c.title as course_title,
                    u.name as student_name,
                    p.amount as payment_amount,
                    p.status as payment_status
                FROM courses c
                LEFT JOIN enrollments e ON c.id = e.course_id
                LEFT JOIN users u ON e.user_id = u.id
                LEFT JOIN payments p ON e.id = p.enrollment_id
            `;

            db.all(query, [], (err, rows) => {
                if (err) return reject(err);

                const reportMap = {};

                rows.forEach(row => {
                    if (!reportMap[row.course_id]) {
                        reportMap[row.course_id] = {
                            course: row.course_title,
                            revenue: 0,
                            students: []
                        };
                    }

                    if (row.student_name) {
                        const paid = (row.payment_status === 'PAID') ? row.payment_amount : 0;
                        if (row.payment_status === 'PAID') {
                            reportMap[row.course_id].revenue += row.payment_amount;
                        }
                        reportMap[row.course_id].students.push({
                            student: row.student_name,
                            paid: paid
                        });
                    }
                });

                resolve(Object.values(reportMap));
            });
        });
    }
}

module.exports = ReportModel;
