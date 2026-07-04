# URL Shortener

A production-quality URL Shortener backend built with **Express.js** and **SQLite**. Accepts long URLs, generates unique short codes, stores the mappings, and redirects short URLs to their original destinations.

---

## Features

- **Shorten URLs** — POST a long URL and receive a unique short code.
- **Redirect** — Visit the short URL and get redirected (HTTP 302) to the original.
- **Click Tracking** — Every redirect increments a per-URL click counter.
- **List All URLs** — Retrieve every stored mapping, newest first.
- **URL Details** — Look up stats for a specific short code.
- **Delete URLs** — Remove a mapping when it's no longer needed.
- **Health Check** — `GET /health` confirms the server is running.
- **Centralized Error Handling** — Consistent JSON error responses for 400, 404, and 500.
- **Input Validation** — Rejects empty bodies, invalid URLs, and non-HTTP(S) schemes.
- **SQL Injection Prevention** — All queries use parameterized statements.
- **Auto-Migration** — The SQLite table is created automatically on startup.

---

## Folder Structure

```
url-shortener/
├── package.json
├── .env.example
├── README.md
├── server.js                  # Entry point
├── database/
│   └── database.js            # SQLite connection & table creation
├── controllers/
│   └── urlController.js       # Request handlers
├── routes/
│   └── urlRoutes.js           # Express Router definitions
├── services/
│   └── urlService.js          # Business logic & DB queries
├── middlewares/
│   ├── errorHandler.js        # Centralized error middleware
│   └── notFound.js            # 404 catch-all middleware
├── utils/
│   └── generateCode.js        # Short code generator (nanoid)
└── db/
    └── urls.db                # SQLite database (auto-created)
```

---

## Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd url-shortener

# Install dependencies
npm install

# Create your .env file (or copy the example)
cp .env.example .env
```

---

## Running the Server

### Production

```bash
npm start
```

### Development (auto-restart with nodemon)

```bash
npm run dev
```

The server starts on the port defined in `.env` (default: **3000**).

---

## Environment Variables

| Variable   | Default                  | Description                      |
| ---------- | ------------------------ | -------------------------------- |
| `PORT`     | `3000`                   | Port the server listens on       |
| `BASE_URL` | `http://localhost:3000`  | Base URL used to build short URLs |

---

## API Documentation

### Health Check

```
GET /health
```

**Response** `200 OK`

```json
{
  "status": "UP"
}
```

---

### Shorten a URL

```
POST /api/shorten
Content-Type: application/json
```

**Request Body**

```json
{
  "longUrl": "https://example.com/very/long/url"
}
```

**Response** `201 Created`

```json
{
  "success": true,
  "message": "Short URL created successfully",
  "data": {
    "shortCode": "AbCd12",
    "shortUrl": "http://localhost:3000/AbCd12",
    "longUrl": "https://example.com/very/long/url"
  }
}
```

**Error Responses**

| Status | Condition                     |
| ------ | ----------------------------- |
| `400`  | Missing or invalid `longUrl`  |
| `400`  | Non-HTTP(S) scheme (ftp, etc) |

---

### Redirect

```
GET /:shortCode
```

- **302 Found** — Redirects to the original URL and increments the click count.
- **404 Not Found** — Short code does not exist.

---

### List All URLs

```
GET /api/urls
```

**Response** `200 OK`

```json
{
  "success": true,
  "message": "URLs retrieved successfully",
  "data": [
    {
      "id": 1,
      "shortCode": "AbCd12",
      "shortUrl": "http://localhost:3000/AbCd12",
      "longUrl": "https://example.com/very/long/url",
      "clickCount": 5,
      "createdAt": "2025-01-15 10:30:00"
    }
  ]
}
```

---

### Get URL Details

```
GET /api/urls/:shortCode
```

**Response** `200 OK`

```json
{
  "success": true,
  "message": "URL retrieved successfully",
  "data": {
    "id": 1,
    "shortCode": "AbCd12",
    "shortUrl": "http://localhost:3000/AbCd12",
    "longUrl": "https://example.com/very/long/url",
    "clickCount": 5,
    "createdAt": "2025-01-15 10:30:00"
  }
}
```

---

### Delete a URL

```
DELETE /api/urls/:shortCode
```

**Response** `200 OK`

```json
{
  "success": true,
  "message": "URL deleted successfully"
}
```

**Error** `404 Not Found` — Short code does not exist.

---

## Sample cURL Requests

```bash
# Shorten a URL
curl -X POST http://localhost:3000/api/shorten \
  -H "Content-Type: application/json" \
  -d '{"longUrl": "https://github.com/expressjs/express"}'

# Redirect (follow the redirect)
curl -L http://localhost:3000/AbCd12

# List all URLs
curl http://localhost:3000/api/urls

# Get URL details
curl http://localhost:3000/api/urls/AbCd12

# Delete a URL
curl -X DELETE http://localhost:3000/api/urls/AbCd12

# Health check
curl http://localhost:3000/health
```

---

## SQLite Details

- **Database file**: `db/urls.db` (auto-created on first startup)
- **WAL mode** enabled for better read concurrency
- **Parameterized queries** used throughout to prevent SQL injection
- The `urls` table is created automatically if it doesn't exist:

```sql
CREATE TABLE IF NOT EXISTS urls (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  short_code  TEXT UNIQUE NOT NULL,
  long_url    TEXT NOT NULL,
  created_at  DATETIME DEFAULT CURRENT_TIMESTAMP,
  click_count INTEGER DEFAULT 0
);
```

---

## Future Improvements

- **Rate Limiting** — Prevent abuse with `express-rate-limit`.
- **Custom Short Codes** — Allow users to choose their own alias.
- **Expiration** — Automatically expire short URLs after a configurable TTL.
- **Analytics Dashboard** — Track referrers, geographic data, and click timelines.
- **User Authentication** — Tie URLs to user accounts with JWT auth.
- **Caching** — Add Redis for high-traffic redirect lookups.
- **Bulk Shortening** — Accept arrays of URLs in a single request.
- **Docker Support** — Containerize with a `Dockerfile` and `docker-compose.yml`.
- **Automated Tests** — Unit and integration tests with Jest / Supertest.
- **Swagger / OpenAPI** — Auto-generated API documentation.

---

## License

MIT
