const { db } = require('../config/database');

class Course {
    static findById(id) {
        return new Promise((resolve, reject) => {
            db.get("SELECT * FROM courses WHERE id = ? AND active = 1", [id], (err, row) => {
                if (err) reject(err);
                else resolve(row);
            });
        });
    }

    static getAll() {
        return new Promise((resolve, reject) => {
            db.all("SELECT * FROM courses", [], (err, rows) => {
                if (err) reject(err);
                else resolve(rows);
            });
        });
    }
}

module.exports = Course;
