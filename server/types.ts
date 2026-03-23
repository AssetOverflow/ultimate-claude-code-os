export interface Event {
  id?: number;
  session_id: string;
  timestamp: string;
  event_type: string;
  source_app: string;
  agent_id?: string;
  agent_type?: 'primary' | 'builder' | 'validator' | 'meta' | string;
  spec_id?: string;
  plan_id?: string;
  tool_name?: string;
  path?: string;
  message?: string;
  data?: string; // JSON string for arbitrary data
  
  // Safety flags
  blocked?: boolean;
  ask?: boolean;
  pattern_name?: string;
  path_class?: 'zeroAccess' | 'readOnly' | 'noDelete' | string;
}

export interface SessionSummary {
  session_id: string;
  source_app: string;
  agent_type: string;
  start_time: string;
  last_event_time: string;
  total_events: number;
  tool_calls: number;
  failures: number;
  safety_incidents: number;
}
