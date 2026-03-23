import { Database } from "bun:sqlite";
import { type Event } from "./types";

const db = new Database("events.sqlite");

// Initialize Database
db.run(`
  CREATE TABLE IF NOT EXISTS events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_id TEXT,
    timestamp TEXT,
    event_type TEXT,
    source_app TEXT,
    agent_id TEXT,
    agent_type TEXT,
    spec_id TEXT,
    plan_id TEXT,
    tool_name TEXT,
    path TEXT,
    message TEXT,
    data TEXT,
    blocked INTEGER DEFAULT 0,
    ask INTEGER DEFAULT 0,
    pattern_name TEXT,
    path_class TEXT
  )
`);

const clients = new Set<any>();

const server = Bun.serve({
  port: 3001,
  async fetch(req, server) {
    const url = new URL(req.url);

    // REST API for fetching events
    if (req.method === "GET" && url.pathname === "/events") {
      const sessionId = url.searchParams.get("session_id");
      let query = "SELECT * FROM events";
      const params: any[] = [];

      if (sessionId) {
        query += " WHERE session_id = ?";
        params.push(sessionId);
      }

      query += " ORDER BY timestamp DESC LIMIT 100";
      const events = db.query(query).all(...params);
      return Response.json(events);
    }

    // REST API for summaries
    if (req.method === "GET" && url.pathname === "/sessions") {
      const query = `
        SELECT 
          session_id, 
          source_app, 
          agent_type, 
          MIN(timestamp) as start_time, 
          MAX(timestamp) as last_event_time,
          COUNT(*) as total_events,
          SUM(CASE WHEN event_type LIKE '%ToolUse' THEN 1 ELSE 0 END) as tool_calls,
          SUM(CASE WHEN event_type LIKE '%Failure' THEN 1 ELSE 0 END) as failures,
          SUM(CASE WHEN blocked = 1 OR ask = 1 THEN 1 ELSE 0 END) as safety_incidents
        FROM events
        GROUP BY session_id
        ORDER BY last_event_time DESC
      `;
      const summaries = db.query(query).all();
      return Response.json(summaries);
    }

    // Ingest events
    if (req.method === "POST" && url.pathname === "/events") {
      const event: Event = await req.json();
      
      const insert = db.prepare(`
        INSERT INTO events (
          session_id, timestamp, event_type, source_app, agent_id, agent_type, 
          spec_id, plan_id, tool_name, path, message, data, blocked, ask, 
          pattern_name, path_class
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
      `);

      insert.run(
        event.session_id,
        event.timestamp || new Date().toISOString(),
        event.event_type,
        event.source_app,
        event.agent_id || null,
        event.agent_type || null,
        event.spec_id || null,
        event.plan_id || null,
        event.tool_name || null,
        event.path || null,
        event.message || null,
        event.data || null,
        event.blocked ? 1 : 0,
        event.ask ? 1 : 0,
        event.pattern_name || null,
        event.path_class || null
      );

      // Broadcast to WebSockets
      clients.forEach(client => {
        client.send(JSON.stringify(event));
      });

      return Response.json({ status: "ok" });
    }

    // WebSocket Upgrade
    if (server.upgrade(req)) {
      return;
    }

    return new Response("Not Found", { status: 404 });
  },
  websocket: {
    open(ws) {
      clients.add(ws);
      console.log("Client connected");
    },
    message(ws, message) {
      console.log("Received message:", message);
    },
    close(ws) {
      clients.delete(ws);
      console.log("Client disconnected");
    },
  },
});

console.log(`Server running at http://localhost:${server.port}`);