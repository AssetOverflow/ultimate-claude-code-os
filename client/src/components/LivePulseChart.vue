<script setup lang="ts">
import { computed } from 'vue'
import { type SessionSummary } from '../types'

const props = defineProps<{
  sessions: SessionSummary[]
}>()

const activeCount = computed(() => props.sessions.length)
const totalFailureCount = computed(() => props.sessions.reduce((acc, s) => acc + s.failures, 0))
const totalSafetyCount = computed(() => props.sessions.reduce((acc, s) => acc + s.safety_incidents, 0))

// Mock data for the pulse bars
const pulseBars = Array.from({ length: 48 }, (_, i) => ({
  id: i,
  height: Math.floor(Math.random() * 60) + 10,
  intensity: Math.random()
}))
</script>

<template>
  <div class="bg-dark-lighter border border-slate-800 rounded-2xl p-6 shadow-2xl relative overflow-hidden">
    <!-- Abstract Background Pulse -->
    <div class="absolute inset-0 opacity-10 pointer-events-none flex items-end gap-1 px-4">
      <div v-for="bar in pulseBars" :key="bar.id" 
        class="flex-1 bg-primary rounded-t-sm transition-all duration-1000 animate-pulse"
        :style="{ height: bar.height + '%', animationDelay: bar.id * 100 + 'ms' }">
      </div>
    </div>

    <div class="relative z-10 flex flex-col md:flex-row justify-between items-center gap-8">
      <div class="flex-1">
        <div class="flex items-center gap-3 mb-6">
          <div class="p-3 bg-primary/10 rounded-2xl border border-primary/20">
            <svg class="w-6 h-6 text-primary" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z" />
            </svg>
          </div>
          <div>
            <h2 class="text-2xl font-black text-white tracking-tight">System Pulse</h2>
            <p class="text-sm text-slate-500 font-medium">Real-time infrastructure health and agent activity telemetry.</p>
          </div>
        </div>

        <div class="grid grid-cols-3 gap-6">
          <div>
            <div class="text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-1.5">Live Sessions</div>
            <div class="flex items-baseline gap-2">
              <span class="text-4xl font-black text-white">{{ activeCount }}</span>
              <span class="text-success text-xs font-bold font-mono">↑ 12%</span>
            </div>
          </div>
          <div class="border-l border-slate-800 pl-6">
            <div class="text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-1.5">Failures (24h)</div>
            <div class="flex items-baseline gap-2">
              <span class="text-4xl font-black" :class="totalFailureCount > 0 ? 'text-danger' : 'text-slate-700'">{{ totalFailureCount }}</span>
              <span class="text-slate-600 text-[10px] font-bold">Stable</span>
            </div>
          </div>
          <div class="border-l border-slate-800 pl-6">
            <div class="text-[10px] font-bold text-slate-500 uppercase tracking-widest mb-1.5">Safety Blocks</div>
            <div class="flex items-baseline gap-2">
              <span class="text-4xl font-black" :class="totalSafetyCount > 0 ? 'text-warning' : 'text-slate-700'">{{ totalSafetyCount }}</span>
              <span class="text-warning text-[10px] font-bold">Active</span>
            </div>
          </div>
        </div>
      </div>

      <div class="w-full md:w-64 bg-dark/40 border border-slate-800/50 rounded-2xl p-5 backdrop-blur-sm">
        <div class="flex justify-between items-center mb-4">
          <span class="text-xs font-bold text-slate-400 uppercase tracking-widest">Network Load</span>
          <span class="px-1.5 py-0.5 bg-success/20 text-success rounded text-[10px] font-bold">Optimal</span>
        </div>
        <div class="space-y-4">
          <div v-for="i in 3" :key="i" class="space-y-1.5">
            <div class="flex justify-between text-[10px] font-mono">
              <span class="text-slate-500">Node-0{{ i }}</span>
              <span class="text-slate-400">{{ Math.floor(Math.random() * 30) + 10 }}ms</span>
            </div>
            <div class="h-1 bg-slate-800 rounded-full overflow-hidden">
              <div class="h-full bg-slate-600 transition-all duration-1000" :style="{ width: Math.floor(Math.random() * 40) + 20 + '%' }"></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
