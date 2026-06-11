const crypto = require('crypto');

function hashPassword(pwd) {
    // Usando scryptSync para uma derivação de chave mais segura que o badCrypto anterior
    const salt = crypto.randomBytes(16).toString('hex');
    const hash = crypto.scryptSync(pwd, salt, 64).toString('hex');
    return `${salt}:${hash}`;
}

function verifyPassword(pwd, storedHash) {
    const [salt, hash] = storedHash.split(':');
    const key = crypto.scryptSync(pwd, salt, 64).toString('hex');
    return key === hash;
}

module.exports = { hashPassword, verifyPassword };
