---
id: "postgres-best-practices"
name: "PostgreSQL Best Practices & Optimization"
framework: "postgres"
version: "1.0.0"
triggers:
  dependency_contains: ["postgres"]
  file_patterns: ["**/*.sql"]
conflicts_with: []
tokens_budget: 450
---

# PostgreSQL Best Practices & Query Optimization

Production guidelines for schema design, indexing, transactions, and connection management in PostgreSQL databases.

## 1. Schema & Indexing Strategy
- Always use `BIGINT` or `UUIDv7` for primary keys on high-volume tables.
- Use `TIMESTAMPTZ` instead of `TIMESTAMP` to ensure explicit UTC timezone persistence.
- Add **B-Tree** indices on foreign keys and columns frequently queried with equality/range (`=`, `<`, `>`).
- Add **GIN** indices on JSONB columns, arrays, and full-text search vectors.
- Create partial indices (`WHERE is_active = true`) to index high-traffic hot rows without wasting index memory.

## 2. Query Patterns & Transactions
- Avoid `SELECT *`; explicitly list required column names to leverage index-only scans.
- Use parameterized queries or prepared statements to prevent SQL injection and reuse query execution plans.
- Keep transaction blocks (`BEGIN ... COMMIT`) as short as possible to avoid long-running locks on tables.
- Use `EXPLAIN (ANALYZE, BUFFERS)` to diagnose slow queries and verify that sequential scans are eliminated on large tables.

## 3. Connection Pooling
- Never open unbounded client connections directly to PostgreSQL; route through PgBouncer or Supabase connection pooling in transaction mode.
