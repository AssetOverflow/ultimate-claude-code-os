<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { type Event } from '../types'

const safetyEvents = ref<Event[]>([])

onMounted(async () => {
  const res = await fetch('http://localhost:3001/events')
  const allEvents = await res.json()
  safetyEvents.value = allEvents.filter((e: Event) => e.blocked || e.ask || e.event_type.includes('Failure'))
})
</script>

<template>
  <div class="bg-dark-lighter border border-slate-800 rounded-xl overflow-hidden shadow-2xl">
    <div class="p-6 border-b border-slate-800 flex justify-between items-center bg-slate-800/10">
      <div>
        <h2 class="text-xl font-bold text-slate-100 flex items-center gap-2">
          <span class="text-danger">🛡️</span> Safety & Incidents
        </h2>
        <p class="text-sm text-slate-500 mt-1">Real-time monitoring of blocked tools and execution failures.</p>
      </div>
      <div class="flex gap-2">
        <span class="px-3 py-1 bg-danger/10 text-danger rounded-full text-xs font-bold border border-danger/20">Damage Control Active</span>
      </div>
    </div>

    <div class="overflow-x-auto">
      <table class="w-full text-left text-sm">
        <thead>
          <tr class="bg-dark/50 text-slate-400 font-mono text-[10px] uppercase tracking-wider">
            <th class="px-6 py-4">Timestamp</th>
            <th class="px-6 py-4">Context</th>
            <th class="px-6 py-4">Incident</th>
            <th class="px-6 py-4">Pattern / Path</th>
            <th class="px-6 py-4 text-right">Action</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-800/50">
          <tr v-for="event in safetyEvents" :key="event.id" class="hover:bg-slate-800/30 transition-colors">
            <td class="px-6 py-4 font-mono text-slate-500 whitespace-nowrap">{{ new Date(event.timestamp).toLocaleString() }}</td>
            <td class="px-6 py-4">
              <div class="font-mono text-xs text-slate-300">{{ event.agent_id?.slice(0, 8) }}...</div>
              <div class="text-[10px] text-slate-500 uppercase">{{ event.agent_type }} / {{ event.source_app }}</div>
            </td>
            <td class="px-6 py-4">
              <div class="flex items-center gap-2">
                <span v-if="event.blocked" class="w-2 h-2 bg-danger rounded-full shadow-[0_0_8px_rgba(239,68,68,0.5)]"></span>
                <span v-else-if="event.ask" class="w-2 h-2 bg-warning rounded-full shadow-[0_0_8px_rgba(245,158,11,0.5)]"></span>
                <span v-else class="w-2 h-2 bg-slate-600 rounded-full"></span>
                <span class="font-bold text-slate-200">{{ event.tool_name }}</span>
              </div>
              <div class="text-xs text-slate-400 mt-1">{{ event.message || event.event_type }}</div>
            </td>
            <td class="px-6 py-4 font-mono text-xs">
              <div v-if="event.pattern_name" class="text-warning mb-1">Pattern: {{ event.pattern_name }}</div>
              <div v-if="event.path" class="text-slate-500 break-all max-w-xs">{{ event.path }}</div>
              <div v-if="event.path_class" class="inline-block px-1.5 py-0.5 bg-slate-800 rounded mt-1 text-[10px] text-slate-400">{{ event.path_class }}</div>
            </td>
            <td class="px-6 py-4 text-right">
              <button v-if="event.ask" class="px-3 py-1 bg-primary/20 text-primary hover:bg-primary/30 border border-primary/30 rounded text-xs font-bold transition-all">Authorize</button>
              <span v-else-if="event.blocked" class="text-danger font-bold text-xs uppercase opacity-70">Enforced</span>
              <span v-else class="text-slate-600 text-xs">Reported</span>
            </td>
          </tr>
          <tr v-if="safetyEvents.length === 0">
            <td colspan="5" class="px-6 py-12 text-center text-slate-600">
              <div class="text-4xl mb-3">✅</div>
              <div class="text-lg">No safety incidents detected.</div>
              <p class="text-sm">Agents are operating within designated safety envelopes.</p>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>
