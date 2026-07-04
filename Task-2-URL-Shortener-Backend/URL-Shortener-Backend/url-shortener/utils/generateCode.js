const { nanoid } = require('nanoid');

const CODE_LENGTH = 6;

/**
 * Generates a URL-safe short code using nanoid.
 * @returns {string} A random alphanumeric short code.
 */
function generateCode() {
  return nanoid(CODE_LENGTH);
}

module.exports = { generateCode };
