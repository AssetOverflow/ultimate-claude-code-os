<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { type Event } from '../types'

const specs = ref<any[]>([])

onMounted(async () => {
  const res = await fetch('http://localhost:3001/events')
  const allEvents = await res.json()
  
  // Group by spec_id
  const specMap = new Map()
  allEvents.forEach((e: Event) => {
    if (e.spec_id) {
      if (!specMap.has(e.spec_id)) {
        specMap.set(e.spec_id, {
          id: e.spec_id,
          source_app: e.source_app,
          status: 'active', // Default
          agents: new Set(),
          eventCount: 0,
          lastActive: e.timestamp
        })
      }
      const s = specMap.get(e.spec_id)
      s.agents.add(e.agent_id)
      s.eventCount++
      if (new Date(e.timestamp) > new Date(s.lastActive)) s.lastActive = e.timestamp
    }
  })
  specs.value = Array.from(specMap.values())
})
</script>

<template>
  <div class="grid grid-cols-1 gap-6">
    <div v-for="spec in specs" :key="spec.id" 
      class="bg-dark-lighter border border-slate-800 rounded-xl p-6 hover:border-primary/40 transition-all flex justify-between items-center group">
      <div class="flex items-center gap-6">
        <div class="w-12 h-12 bg-slate-800 rounded-lg flex items-center justify-center text-2xl group-hover:bg-primary/20 transition-colors">
          📄
        </div>
        <div>
          <div class="flex items-center gap-3 mb-1">
            <h3 class="text-lg font-bold text-slate-200">{{ spec.id }}</h3>
            <span class="px-2 py-0.5 bg-emerald-500/10 text-emerald-500 border border-emerald-500/20 rounded text-[10px] font-bold uppercase tracking-wider">
              {{ spec.status }}
            </span>
          </div>
          <p class="text-sm text-slate-500 font-mono">{{ spec.source_app }} • {{ spec.agents.size }} Agents Involved</p>
        </div>
      </div>

      <div class="flex items-center gap-8">
        <div class="text-center">
          <div class="text-[10px] text-slate-500 uppercase font-mono mb-1">Progress</div>
          <div class="w-32 h-1.5 bg-slate-800 rounded-full overflow-hidden">
            <div class="h-full bg-primary" :style="{ width: '65%' }"></div>
          </div>
        </div>
        <div class="text-right min-w-[120px]">
          <div class="text-[10px] text-slate-500 uppercase font-mono mb-0.5">Events</div>
          <div class="text-xl font-bold text-slate-300">{{ spec.eventCount }}</div>
        </div>
        <button class="p-2 hover:bg-slate-700 rounded-lg transition-colors text-slate-500 hover:text-primary">
          <span class="text-xl">→</span>
        </button>
      </div>
    </div>

    <div v-if="specs.length === 0" class="py-20 text-center border-2 border-dashed border-slate-800 rounded-2xl">
      <div class="text-5xl mb-4 grayscale opacity-50">🧭</div>
      <h3 class="text-xl font-bold text-slate-400">No active specs found.</h3>
      <p class="text-slate-600 mt-2 max-w-md mx-auto">Initiate a plan with <code class="bg-slate-800 px-1.5 py-0.5 rounded text-primary">/plan-draft</code> to see spec-driven progress here.</p>
    </div>
  </div>
</template>
