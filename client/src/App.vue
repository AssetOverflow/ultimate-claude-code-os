<script setup lang="ts">
import { ref, onMounted } from 'vue'
import SessionGrid from './components/SessionGrid.vue'
import AgentLanes from './components/AgentLanes.vue'
import SafetyPanel from './components/SafetyPanel.vue'
import SpecsPanel from './components/SpecsPanel.vue'
import LivePulseChart from './components/LivePulseChart.vue'

const activeTab = ref('sessions')
const sessions = ref([])

const fetchSessions = async () => {
  const res = await fetch('http://localhost:3001/sessions')
  sessions.value = await res.json()
}

onMounted(() => {
  fetchSessions()
  setInterval(fetchSessions, 5000)
})
</script>

<template>
  <div class="min-h-screen bg-dark text-slate-200">
    <header class="border-b border-slate-800 bg-dark-lighter p-4 flex justify-between items-center sticky top-0 z-50">
      <div class="flex items-center gap-3">
        <div class="w-8 h-8 bg-primary rounded-lg flex items-center justify-center font-bold text-white">C</div>
        <h1 class="text-xl font-bold tracking-tight">Agent Ops Console</h1>
      </div>
      
      <nav class="flex gap-1 bg-dark p-1 rounded-lg border border-slate-700">
        <button 
          @click="activeTab = 'sessions'"
          :class="['px-4 py-1.5 rounded-md transition-all', activeTab === 'sessions' ? 'bg-primary text-white shadow-lg' : 'hover:bg-slate-800']"
        >
          Sessions
        </button>
        <button 
          @click="activeTab = 'agents'"
          :class="['px-4 py-1.5 rounded-md transition-all', activeTab === 'agents' ? 'bg-primary text-white shadow-lg' : 'hover:bg-slate-800']"
        >
          Agents
        </button>
        <button 
          @click="activeTab = 'safety'"
          :class="['px-4 py-1.5 rounded-md transition-all', activeTab === 'safety' ? 'bg-primary text-white shadow-lg' : 'hover:bg-slate-800']"
        >
          Safety
        </button>
        <button 
          @click="activeTab = 'specs'"
          :class="['px-4 py-1.5 rounded-md transition-all', activeTab === 'specs' ? 'bg-primary text-white shadow-lg' : 'hover:bg-slate-800']"
        >
          Specs
        </button>
      </nav>
      
      <div class="flex items-center gap-4 text-sm text-slate-400">
        <div class="flex items-center gap-2">
          <span class="w-2 h-2 bg-success rounded-full animate-pulse"></span>
          Live
        </div>
      </div>
    </header>

    <main class="p-6 max-w-[1600px] mx-auto space-y-6">
      <LivePulseChart :sessions="sessions" />

      <SessionGrid v-if="activeTab === 'sessions'" :sessions="sessions" />
      <AgentLanes v-if="activeTab === 'agents'" />
      <SafetyPanel v-if="activeTab === 'safety'" />
      <SpecsPanel v-if="activeTab === 'specs'" />
    </main>
  </div>
</template>
