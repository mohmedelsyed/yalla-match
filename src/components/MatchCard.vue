
<script setup>
import { computed } from 'vue'

const props = defineProps({
  match: {
    type: Object,
    required: true
  }
})

// Calculate joined players
const joinedPlayers = computed(() => {
  if (Array.isArray(props.match.players)) {
    return props.match.players.length
  }

  return Number(props.match.playersJoined) || 0
})

// Calculate remaining spots
const remainingPlayers = computed(() => {
  return Math.max(
    0,
    Number(props.match.maxPlayers) - joinedPlayers.value
  )
})

// Calculate progress percentage
const progressPercentage = computed(() => {
  const max = Number(props.match.maxPlayers) || 1

  return Math.min(
    100,
    (joinedPlayers.value / max) * 100
  )
})
</script>

<template>
  <div class="match-card">

    <div class="match-top">
      <span class="match-status">
        <span class="status-dot"></span>
        OPEN FOR PLAYERS
      </span>

      <span class="match-level">
        {{ match.level }}
      </span>
    </div>

    <div class="match-icon">
      <i class="bi bi-trophy-fill"></i>
    </div>

    <h3>{{ match.title }}</h3>

    <div class="match-location">
      <i class="bi bi-geo-alt-fill"></i>
      {{ match.location }}
    </div>

    <div class="match-details">

      <div class="detail-item">
        <i class="bi bi-calendar3"></i>
        <div>
          <span>Date</span>
          <strong>{{ match.date }}</strong>
        </div>
      </div>

      <div class="detail-item">
        <i class="bi bi-clock"></i>
        <div>
          <span>Time</span>
          <strong>{{ match.time }}</strong>
        </div>
      </div>

    </div>

    <div class="players-section">
      <div class="players-info">
        <span>Players Joined</span>

        <strong>
          {{ joinedPlayers }}/{{ match.maxPlayers }}
        </strong>
      </div>

      <div class="progress-track">
        <div
          class="progress-fill"
          :style="{ width: `${progressPercentage}%` }"
        ></div>
      </div>

      <p>
        {{ remainingPlayers }} spots remaining
      </p>
    </div>

    <RouterLink
      :to="`/matches/${match.id}`"
      class="join-btn"
    >
      View Match
      <i class="bi bi-arrow-right"></i>
    </RouterLink>

  </div>
</template>


<style scoped>
.match-card {
  height: 100%;
  padding: 24px;
  background: #101810;
  border: 1px solid #354438;
  border-radius: 16px;
  transition: 0.35s ease;
}

.match-card:hover {
  transform: translateY(-7px);
  border-color: #39D353;
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.25);
}

.match-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
}

.match-status {
  display: flex;
  align-items: center;
  gap: 7px;
  color: #39D353;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.7px;
}

.status-dot {
  width: 7px;
  height: 7px;
  background: #39D353;
  border-radius: 50%;
}

.match-level {
  padding: 6px 10px;
  background: #263329;
  color: #A7B3A8;
  border-radius: 6px;
  font-size: 11px;
}

.match-icon {
  width: 52px;
  height: 52px;
  margin-top: 25px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: rgba(57, 211, 83, 0.1);
  color: #39D353;
  border-radius: 12px;
  font-size: 23px;
}

.match-card h3 {
  color: #fff;
  font-size: 20px;
  font-weight: 800;
  margin: 18px 0 10px;
}

.match-location {
  color: #A7B3A8;
  font-size: 12px;
}

.match-location i {
  color: #39D353;
  margin-right: 5px;
}

.match-details {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
  padding: 22px 0;
  margin-top: 15px;
  border-bottom: 1px solid #354438;
}

.detail-item {
  display: flex;
  align-items: center;
  gap: 10px;
}

.detail-item > i {
  color: #39D353;
  font-size: 18px;
}

.detail-item div {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.detail-item span,
.players-info span {
  color: #758278;
  font-size: 11px;
}

.detail-item strong {
  color: #fff;
  font-size: 11px;
}

.players-section {
  padding: 20px 0;
}

.players-info {
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
}

.players-info strong {
  color: #39D353;
  font-size: 13px;
}

.progress-track {
  width: 100%;
  height: 6px;
  background: #354438;
  border-radius: 10px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: #39D353;
  border-radius: 10px;
}

.players-section p {
  color: #A7B3A8;
  font-size: 11px;
  margin: 9px 0 0;
}

.join-btn {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  width: 100%;
  padding: 12px;
  background: #39D353;
  color: #101810;
  border-radius: 8px;
  text-decoration: none;
  font-size: 13px;
  font-weight: 800;
  transition: 0.3s ease;
}

.join-btn:hover {
  background: #2DBB46;
  color: #101810;
}

@media (max-width: 576px) {
  .match-card {
    padding: 20px;
  }

  .match-details {
    gap: 8px;
  }
}
</style>
