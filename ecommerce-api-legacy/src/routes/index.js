const express = require('express');
const checkoutRoutes = require('./checkoutRoutes');
const reportRoutes = require('./reportRoutes');
const userRoutes = require('./userRoutes');

const router = express.Router();

router.use('/api', checkoutRoutes);
router.use('/api/admin', reportRoutes);
router.use('/api/users', userRoutes);

module.exports = router;
