
import sqlite3
import json
import math

DB_PATH = "mailmind_emails.db"


class LocalCollection:

    def __init__(self):
        self.conn = sqlite3.connect(
            DB_PATH,
            check_same_thread=False
        )

        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS emails (
                id TEXT PRIMARY KEY,
                document TEXT,
                embedding TEXT,
                metadata TEXT
            )
        """)
        self.conn.commit()

    def upsert(self, ids, documents, embeddings, metadatas):
        with self.conn:
            for email_id, document, embedding, metadata in zip(
                ids, documents, embeddings, metadatas
            ):
                self.conn.execute("""
                    INSERT OR REPLACE INTO emails
                    (id, document, embedding, metadata)
                    VALUES (?, ?, ?, ?)
                """, (
                    str(email_id),
                    document,
                    json.dumps(embedding),
                    json.dumps(metadata)
                ))

    def get(self, include=None, where=None):
        rows = self.conn.execute(
            "SELECT id, document, metadata FROM emails"
        ).fetchall()

        if where:
            rows = [
                row for row in rows
                if all(
                    json.loads(row[2]).get(key) == value
                    for key, value in where.items()
                )
            ]

        return {
            "ids": [row[0] for row in rows],
            "documents": [row[1] for row in rows],
            "metadatas": [json.loads(row[2]) for row in rows]
        }

    def query(self, query_embeddings, n_results=3, where=None):
        rows = self.conn.execute(
            "SELECT id, document, embedding, metadata FROM emails"
        ).fetchall()

        query_vector = query_embeddings[0]
        matches = []

        for email_id, document, embedding, metadata in rows:
            metadata_dict = json.loads(metadata)

            if where and not all(
                metadata_dict.get(k) == v
                for k, v in where.items()
            ):
                continue

            stored_vector = json.loads(embedding)

            score = sum(
                a * b for a, b in zip(query_vector, stored_vector)
            )

            matches.append((
                score, email_id, document, metadata_dict
            ))

        matches.sort(key=lambda x: x[0], reverse=True)
        matches = matches[:n_results]

        return {
            "ids": [[x[1] for x in matches]],
            "documents": [[x[2] for x in matches]],
            "metadatas": [[x[3] for x in matches]]
        }


collection = LocalCollection()


def store_email(email_id, email_text, embedding, metadata):
    collection.upsert(
        ids=[str(email_id)],
        documents=[email_text],
        embeddings=[embedding.tolist()],
        metadatas=[metadata]
    )

    print(f"Email {email_id} stored successfully!")
