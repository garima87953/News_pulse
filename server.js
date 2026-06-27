const express = require("express");
const cors = require("cors");
const sqlite3 = require("sqlite3").verbose();

const app = express();
app.use(cors());
app.use(express.json());

const path = require("path");

const db = new sqlite3.Database(
    path.join(__dirname, "../news.db")
);
app.get("/", (req, res) => {
    res.json({ message: "News Pulse API Running" });
});

app.get("/clusters", (req, res) => {
    db.all(
        `SELECT c.id, c.label,
    COUNT(ca.article_id) as article_count
    FROM clusters c
    LEFT JOIN cluster_articles ca
    ON c.id = ca.cluster_id
    GROUP BY c.id`,
        [],
        (err, rows) => {
            if (err) return res.status(500).json(err);
            res.json(rows);
        }
    );
});

app.get("/clusters/:id", (req, res) => {
    db.all(
        `SELECT a.*
    FROM articles a
    JOIN cluster_articles ca
    ON a.id = ca.article_id
    WHERE ca.cluster_id = ?`,
        [req.params.id],
        (err, rows) => {
            if (err) return res.status(500).json(err);
            res.json(rows);
        }
    );
});

app.get("/timeline", (req, res) => {
    db.all(
        `SELECT
      c.id,
      c.label,
      COUNT(a.id) as article_count
    FROM clusters c
    LEFT JOIN cluster_articles ca
    ON c.id = ca.cluster_id
    LEFT JOIN articles a
    ON a.id = ca.article_id
    GROUP BY c.id`,
        [],
        (err, rows) => {
            if (err) return res.status(500).json(err);
            res.json(rows);
        }
    );
});

const PORT = 5000;

app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});