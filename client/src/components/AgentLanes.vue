<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'
import { type Event } from '../types'

const agents = ref<Record<string, Event[]>>({})
const socket = ref<WebSocket | null>(null)

const fetchInitialEvents = async () => {
  const res = await fetch('http://localhost:3001/events')
  const events = await res.json()
  events.forEach((e: Event) => {
    const id = e.agent_id || 'unassigned'
    if (!agents.value[id]) agents.value[id] = []
    agents.value[id].push(e)
  })
}

onMounted(() => {
  fetchInitialEvents()
  socket.value = new WebSocket('ws://localhost:3001')
  socket.value.onmessage = (msg) => {
    const event: Event = JSON.parse(msg.data)
    const id = event.agent_id || 'unassigned'
    if (!agents.value[id]) agents.value[id] = []
    agents.value[id].unshift(event)
  }
})

onUnmounted(() => {
  socket.value?.close()
})

const getAgentColor = (type?: string) => {
  switch(type) {
    case 'builder': return 'bg-indigo-500'
    case 'validator': return 'bg-emerald-500'
    case 'primary': return 'bg-blue-600'
    default: return 'bg-slate-500'
  }
}
</script>

<template>
  <div class="flex gap-6 overflow-x-auto pb-6 -mx-6 px-6 h-[calc(100vh-250px)]">
    <div v-for="(events, agentId) in agents" :key="agentId" 
      class="flex-shrink-0 w-80 bg-dark-lighter border border-slate-800 rounded-xl flex flex-col shadow-xl">
      <div class="p-4 border-b border-slate-800 bg-slate-800/30">
        <div class="flex items-center gap-2 mb-2">
          <div :class="['w-3 h-3 rounded-full', getAgentColor(events[0]?.agent_type)]"></div>
          <span class="text-xs font-bold uppercase tracking-widest text-slate-400">{{ events[0]?.agent_type || 'Agent' }}</span>
        </div>
        <h3 class="font-mono text-sm text-slate-200 truncate">{{ agentId }}</h3>
      </div>
      
      <div class="flex-1 overflow-y-auto p-4 space-y-3 custom-scrollbar">
        <div v-for="event in events" :key="event.id" 
          class="p-3 bg-dark/40 border border-slate-800/50 rounded-lg text-xs hover:border-slate-700 transition-colors">
          <div class="flex justify-between mb-1.5 font-mono text-[10px]">
            <span :class="[
              event.event_type.includes('ToolUse') ? 'text-indigo-400' : 
              event.event_type.includes('Failure') ? 'text-danger' : 'text-slate-500'
            ]">
              {{ event.event_type.replace('Pre', '').replace('Post', '') }}
            </span>
            <span class="text-slate-600">{{ new Date(event.timestamp).toLocaleTimeString() }}</span>
          </div>
          
          <div v-if="event.tool_name" class="font-bold text-slate-300 mb-1 flex items-center gap-1">
            <span class="text-slate-500 opacity-50">/</span> {{ event.tool_name }}
          </div>
          <div class="text-slate-400 line-clamp-2 italic">{{ event.message || event.path || 'No details' }}</div>
          
          <div v-if="event.blocked || event.ask" class="mt-2 flex gap-2">
            <span v-if="event.blocked" class="px-1.5 py-0.5 bg-danger/20 text-danger border border-danger/30 rounded text-[9px] font-bold uppercase">Blocked</span>
            <span v-if="event.ask" class="px-1.5 py-0.5 bg-warning/20 text-warning border border-warning/30 rounded text-[9px] font-bold uppercase">Confirm</span>
          </div>
        </div>
      </div>

      <div class="p-3 border-t border-slate-800 text-[10px] text-slate-500 bg-dark/20 flex justify-between">
        <span>{{ events.length }} events</span>
        <span>Tasks: {{ Array.from(new Set(events.filter(e => e.spec_id).map(e => e.spec_id))).length }}</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.custom-scrollbar::-webkit-scrollbar {
  width: 4px;
}
.custom-scrollbar::-webkit-scrollbar-track {
  background: transparent;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  background: #334155;
  border-radius: 10px;
}
</style>
