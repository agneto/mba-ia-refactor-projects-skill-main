const express = require('express');
const UserController = require('../controllers/UserController');
const router = express.Router();

router.delete('/:id', UserController.delete);

module.exports = router;
