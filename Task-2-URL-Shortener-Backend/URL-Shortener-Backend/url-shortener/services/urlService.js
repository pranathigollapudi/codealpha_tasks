const { getDb } = require('../database/database');
const { generateCode } = require('../utils/generateCode');

/**
 * Creates a shortened URL entry in the database.
 * Regenerates the short code if a collision is detected.
 *
 * @param {string} longUrl - The original URL to shorten.
 * @returns {Promise<object>} The created URL record.
 */
async function createShortUrl(longUrl) {
  const db = getDb();

  // Retry loop to handle the rare case of a short code collision
  const MAX_RETRIES = 5;
  for (let attempt = 0; attempt < MAX_RETRIES; attempt++) {
    const shortCode = generateCode();

    try {
      const result = await new Promise((resolve, reject) => {
        const sql = 'INSERT INTO urls (short_code, long_url) VALUES (?, ?)';
        db.run(sql, [shortCode, longUrl], function (err) {
          if (err) return reject(err);
          resolve({ id: this.lastID, shortCode });
        });
      });

      return {
        id: result.id,
        shortCode: result.shortCode,
        longUrl,
      };
    } catch (err) {
      // SQLITE_CONSTRAINT (code 19) indicates a UNIQUE violation — retry with a new code
      if (err.code === 'SQLITE_CONSTRAINT' && attempt < MAX_RETRIES - 1) {
        continue;
      }
      throw err;
    }
  }

  throw new Error('Failed to generate a unique short code after multiple attempts.');
}

/**
 * Finds a URL record by its short code.
 *
 * @param {string} shortCode
 * @returns {Promise<object|null>}
 */
async function findByShortCode(shortCode) {
  const db = getDb();
  return new Promise((resolve, reject) => {
    const sql = 'SELECT * FROM urls WHERE short_code = ?';
    db.get(sql, [shortCode], (err, row) => {
      if (err) return reject(err);
      resolve(row || null);
    });
  });
}

/**
 * Increments the click count for a given short code atomically.
 *
 * @param {string} shortCode
 * @returns {Promise<void>}
 */
async function incrementClickCount(shortCode) {
  const db = getDb();
  return new Promise((resolve, reject) => {
    const sql = 'UPDATE urls SET click_count = click_count + 1 WHERE short_code = ?';
    db.run(sql, [shortCode], (err) => {
      if (err) return reject(err);
      resolve();
    });
  });
}

/**
 * Returns all stored URLs, ordered by creation date (newest first).
 *
 * @returns {Promise<object[]>}
 */
async function findAll() {
  const db = getDb();
  return new Promise((resolve, reject) => {
    const sql = 'SELECT * FROM urls ORDER BY created_at DESC';
    db.all(sql, [], (err, rows) => {
      if (err) return reject(err);
      resolve(rows);
    });
  });
}

/**
 * Deletes a URL record by its short code.
 *
 * @param {string} shortCode
 * @returns {Promise<boolean>} True if a row was deleted, false if not found.
 */
async function deleteByShortCode(shortCode) {
  const db = getDb();
  return new Promise((resolve, reject) => {
    const sql = 'DELETE FROM urls WHERE short_code = ?';
    db.run(sql, [shortCode], function (err) {
      if (err) return reject(err);
      resolve(this.changes > 0);
    });
  });
}

module.exports = {
  createShortUrl,
  findByShortCode,
  incrementClickCount,
  findAll,
  deleteByShortCode,
};
