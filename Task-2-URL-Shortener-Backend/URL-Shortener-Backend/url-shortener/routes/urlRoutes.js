const express = require('express');
const router = express.Router();
const urlController = require('../controllers/urlController');

// Shorten a URL
router.post('/shorten', urlController.shortenUrl);

// List all URLs
router.get('/urls', urlController.getAllUrls);

// Get single URL details
router.get('/urls/:shortCode', urlController.getUrlByShortCode);

// Delete a URL mapping
router.delete('/urls/:shortCode', urlController.deleteUrl);

module.exports = router;
