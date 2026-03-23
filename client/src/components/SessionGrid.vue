<script setup lang="ts">
import { type SessionSummary } from '../types'

defineProps<{
  sessions: SessionSummary[]
}>()
</script>

<template>
  <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4">
    <div v-for="session in sessions" :key="session.session_id" 
      class="bg-dark-lighter border border-slate-800 rounded-xl p-5 hover:border-primary/50 transition-all group cursor-pointer shadow-sm hover:shadow-primary/10">
      <div class="flex justify-between items-start mb-4">
        <div>
          <div class="flex items-center gap-2 mb-1">
            <span class="text-xs font-mono text-slate-500 uppercase tracking-wider">{{ session.source_app }}</span>
            <span class="px-2 py-0.5 rounded text-[10px] font-bold bg-primary/20 text-primary uppercase">{{ session.agent_type }}</span>
          </div>
          <h3 class="font-mono text-sm font-bold text-slate-200">ID: {{ session.session_id.slice(0, 8) }}...</h3>
        </div>
        <div class="text-right">
          <div class="text-[10px] text-slate-500 uppercase">Started</div>
          <div class="text-xs text-slate-300">{{ new Date(session.start_time).toLocaleTimeString() }}</div>
        </div>
      </div>

      <div class="grid grid-cols-2 gap-3 mb-4">
        <div class="bg-dark/50 p-2 rounded-lg border border-slate-800/50">
          <div class="text-[10px] text-slate-500 uppercase mb-0.5">Events</div>
          <div class="text-lg font-bold text-sky-400">{{ session.total_events }}</div>
        </div>
        <div class="bg-dark/50 p-2 rounded-lg border border-slate-800/50">
          <div class="text-[10px] text-slate-500 uppercase mb-0.5">Tool Calls</div>
          <div class="text-lg font-bold text-indigo-400">{{ session.tool_calls }}</div>
        </div>
        <div class="bg-dark/50 p-2 rounded-lg border border-slate-800/50">
          <div class="text-[10px] text-slate-500 uppercase mb-0.5">Failures</div>
          <div class="text-lg font-bold" :class="session.failures > 0 ? 'text-danger' : 'text-slate-600'">{{ session.failures }}</div>
        </div>
        <div class="bg-dark/50 p-2 rounded-lg border border-slate-800/50">
          <div class="text-[10px] text-slate-500 uppercase mb-0.5">Safety</div>
          <div class="text-lg font-bold" :class="session.safety_incidents > 0 ? 'text-warning' : 'text-slate-600'">{{ session.safety_incidents }}</div>
        </div>
      </div>

      <div class="flex items-center justify-between text-[10px] text-slate-400 border-t border-slate-800/50 pt-3 group-hover:border-primary/30">
        <span>Last active: {{ new Date(session.last_event_time).toLocaleTimeString() }}</span>
        <span class="text-primary opacity-0 group-hover:opacity-100 transition-opacity">Details →</span>
      </div>
    </div>
  </div>
</template>
