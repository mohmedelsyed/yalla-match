
<script setup>
const stats = [
  {
    title: 'Total Pitches',
    value: '3',
    icon: 'bi-dribbble',
    color: 'green'
  },
  {
    title: 'Total Bookings',
    value: '28',
    icon: 'bi-calendar-check',
    color: 'blue'
  },
  {
    title: 'Pending Bookings',
    value: '5',
    icon: 'bi-clock-history',
    color: 'orange'
  },
  {
    title: 'Total Revenue',
    value: '12,500 EGP',
    icon: 'bi-wallet2',
    color: 'purple'
  }
]
</script>

<template>
  <section class="stats-grid">
    <div
      v-for="stat in stats"
      :key="stat.title"
      class="stat-card"
    >
      <div class="stat-icon" :class="stat.color">
        <i class="bi" :class="stat.icon"></i>
      </div>

      <div>
        <span>{{ stat.title }}</span>
        <h2>{{ stat.value }}</h2>
      </div>
    </div>
  </section>
</template>

<style scoped>
.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
  margin-bottom: 55px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 22px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 13px;
}

.stat-icon {
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  border-radius: 10px;
  font-size: 22px;
}

.stat-icon.green {
  background: #39D35320;
  color: #39D353;
}

.stat-icon.blue {
  background: #3498db20;
  color: #3498db;
}

.stat-icon.orange {
  background: #f39c1220;
  color: #f39c12;
}

.stat-icon.purple {
  background: #9b59b620;
  color: #bb83dc;
}

.stat-card span {
  display: block;
  color: #A7B3A8;
  font-size: 12px;
}

.stat-card h2 {
  font-size: 22px;
  margin: 6px 0 0;
}

@media (max-width: 992px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 576px) {
  .stats-grid {
    grid-template-columns: 1fr;
  }
}
</style>
