
<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import { getCurrentUser } from '../../data/auth'

const API_URL = 'http://127.0.0.1:5000'

const route = useRoute()
const currentUser = getCurrentUser()

const match = ref(null)
const loading = ref(true)
const submitting = ref(false)
const error = ref('')

const isOrganizer = computed(() => {
  return Boolean(
    match.value &&
    currentUser &&
    String(match.value.organizerId) === String(currentUser.id)
  )
})

const isCompleted = computed(() => {
  return match.value?.status?.toLowerCase() === 'completed'
})

const joined = computed(() => {
  if (!match.value || !currentUser) return false

  return match.value.players.some(player =>
    String(player.id) === String(currentUser.id)
  )
})

const remainingSlots = computed(() => {
  if (!match.value) return 0

  return Math.max(
    0,
    Number(match.value.maxPlayers) - Number(match.value.playersJoined)
  )
})

const progress = computed(() => {
  if (!match.value || !match.value.maxPlayers) return 0

  return Math.min(
    100,
    (match.value.playersJoined / match.value.maxPlayers) * 100
  )
})

async function loadMatch() {
  loading.value = true
  error.value = ''

  try {
    const response = await fetch(`${API_URL}/matches`)
    const data = await response.json()

    if (!response.ok || !data.success) {
      throw new Error(data.message || 'Could not load matches.')
    }

    const foundMatch = data.matches.find(
      item => String(item.id) === String(route.params.id)
    )

    if (!foundMatch) {
      match.value = null
      return
    }

    match.value = {
      ...foundMatch,
      players: Array.isArray(foundMatch.players)
        ? foundMatch.players
        : [],
      playersJoined: Number(foundMatch.playersJoined) || 0
    }

  } catch (err) {
    error.value = err.message || 'Cannot connect to the server.'
  } finally {
    loading.value = false
  }
}

async function joinMatch() {
  if (!currentUser) {
    alert('Please login before joining a match.')
    return
  }

  if (!match.value || submitting.value) return

  if (joined.value) return

  if (isCompleted.value) {
    alert('This match has been completed.')
    return
  }

  if (remainingSlots.value <= 0) {
    alert('This match is full.')
    return
  }

  submitting.value = true

  try {
    const response = await fetch(
      `${API_URL}/matches/${match.value.id}/join`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          player_id: currentUser.id
        })
      }
    )

    const data = await response.json()

    if (!response.ok || !data.success) {
      throw new Error(data.message || 'Could not join match.')
    }

    match.value = data.match

    alert('You joined the match successfully!')

  } catch (err) {
    alert(err.message || 'Could not join match.')
    await loadMatch()
  } finally {
    submitting.value = false
  }
}

async function leaveMatch() {
  if (!match.value || !currentUser || submitting.value) return

  if (isOrganizer.value) {
    alert('The organizer cannot leave their own match.')
    return
  }

  const confirmed = confirm(
    'Are you sure you want to leave this match?'
  )

  if (!confirmed) return

  submitting.value = true

  try {
    const response = await fetch(
      `${API_URL}/matches/${match.value.id}/join`,
      {
        method: 'DELETE',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          player_id: currentUser.id
        })
      }
    )

    const data = await response.json()

    if (!response.ok || !data.success) {
      throw new Error(data.message || 'Could not leave match.')
    }

    match.value = data.match

    alert('You left the match successfully!')

  } catch (err) {
    alert(err.message || 'Could not leave match.')
    await loadMatch()
  } finally {
    submitting.value = false
  }
}


async function endMatch() {
  if (!match.value || !currentUser || submitting.value) return

  if (!isOrganizer.value) {
    alert('Only the organizer can end this match.')
    return
  }

  if (isCompleted.value) return

  const confirmed = confirm(
    'Are you sure you want to end this match?'
  )

  if (!confirmed) return

  submitting.value = true

  try {
    const response = await fetch(
      `${API_URL}/matches/${match.value.id}/end`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          organizer_id: currentUser.id
        })
      }
    )

    const data = await response.json()

    if (!response.ok || !data.success) {
      throw new Error(data.message || 'Could not end match.')
    }

    match.value = data.match

    alert('Match completed successfully!')

  } catch (err) {
    alert(err.message || 'Could not end match.')
    await loadMatch()
  } finally {
    submitting.value = false
  }
}


onMounted(loadMatch)
</script>

<template>
  <Navbar />

  <main class="match-details-page">
    <div class="container">

      <RouterLink to="/matches" class="back-link">
        <i class="bi bi-arrow-left"></i>
        Back to Matches
      </RouterLink>

      <div v-if="loading" class="loading-state">
        <div class="spinner-border text-success"></div>
        <p>Loading match details...</p>
      </div>

      <div v-else-if="error" class="not-found">
        <i class="bi bi-exclamation-circle"></i>
        <h2>Connection Error</h2>
        <p>{{ error }}</p>
        <button class="join-btn" @click="loadMatch">
          Try Again
        </button>
      </div>

      <div v-else-if="match" class="details-layout">

        <section class="details-main">

          <div class="details-banner">
            <div class="banner-overlay"></div>

            <div class="banner-content">
              <span class="level-badge">{{ match.level }}</span>
              <h1>{{ match.title }}</h1>

              <p>
                <i class="bi bi-geo-alt"></i>
                {{ match.location }}
              </p>
            </div>
          </div>

          <div class="details-card">
            <h2>Match Information</h2>

            <p class="match-description">
              {{ match.description }}
            </p>

            <div class="info-grid">

              <div class="info-item">
                <i class="bi bi-calendar-event"></i>
                <div>
                  <span>Date</span>
                  <strong>{{ match.date }}</strong>
                </div>
              </div>

              <div class="info-item">
                <i class="bi bi-clock"></i>
                <div>
                  <span>Time</span>
                  <strong>{{ match.time }}</strong>
                </div>
              </div>

              <div class="info-item">
                <i class="bi bi-people"></i>
                <div>
                  <span>Format</span>
                  <strong>{{ match.format }}</strong>
                </div>
              </div>

              <div class="info-item">
                <i class="bi bi-geo-alt"></i>
                <div>
                  <span>Pitch</span>
                  <strong>{{ match.pitchName }}</strong>
                </div>
              </div>

            </div>
          </div>

          <div class="details-card players-card">

            <div class="card-heading">
              <div>
                <h2>Players Joined</h2>
                <p>Meet the players in this match</p>
              </div>

              <span class="players-count">
                {{ match.playersJoined }}/{{ match.maxPlayers }}
              </span>
            </div>

            <div v-if="match.players.length" class="players-grid">

              <div
                v-for="player in match.players"
                :key="player.id"
                class="player-item"
              >
                <div class="player-avatar">
                  {{ player.avatar }}
                </div>

                <strong>{{ player.name }}</strong>
                <span>Skill {{ player.skill }}</span>
              </div>

            </div>

            <p v-else class="empty-players">
              No players have joined yet.
            </p>

            <div v-if="joined" class="your-join-message">
              <i class="bi bi-check-circle-fill"></i>
              You have joined this match!
            </div>

          </div>

        </section>

        <aside class="details-sidebar">

          <div class="booking-card">

            <span class="sidebar-label">
              PLAYER CONTRIBUTION
            </span>

            <div class="price">
              <strong>{{ match.price }}</strong>
              <span>EGP / player</span>
            </div>

            <div class="slots-info">

              <div>
                <span>Available Slots</span>
                <strong>{{ remainingSlots }}</strong>
              </div>

              <div class="progress-track">
                <div
                  class="progress-fill"
                  :style="{ width: `${progress}%` }"
                ></div>
              </div>

              <small>
                {{ match.playersJoined }}
                players joined out of {{ match.maxPlayers }}
              </small>

            </div>

            <button
              v-if="!joined && !isCompleted"
              class="join-btn"
              :disabled="remainingSlots <= 0 || submitting"
              @click="joinMatch"
            >
              {{
                submitting
                  ? 'Please wait...'
                  : remainingSlots > 0
                    ? 'Join Match'
                    : 'Match Full'
              }}
              <i class="bi bi-arrow-right"></i>
            </button>

            <button
              v-else-if="joined && !isCompleted && !isOrganizer"
              class="leave-btn"
              :disabled="submitting"
              @click="leaveMatch"
            >
              {{ submitting ? 'Please wait...' : 'Leave Match' }}
            </button>

            <div v-if="isOrganizer" class="organizer-message">
              <i class="bi bi-star-fill"></i>
              You are the match organizer
            </div>

            <button
              v-if="isOrganizer && !isCompleted"
              class="end-match-btn"
              @click="endMatch"
            >
              <i class="bi bi-flag-fill"></i>
              End Match
            </button>

            <div v-if="isCompleted" class="completed-message">
              <i class="bi bi-check-circle-fill"></i>
              Match Completed
            </div>

            <RouterLink
              v-if="isCompleted && joined"
              :to="`/matches/${match.id}/rate`"
              class="formation-btn"
            >
              <i class="bi bi-star-fill"></i>
              Rate Players
            </RouterLink>

            <RouterLink
              v-if="joined && !isCompleted"
              :to="`/matches/${match.id}/formation`"
              class="formation-btn"
            >
              <i class="bi bi-people-fill"></i>
              Create Teams
            </RouterLink>

            <div class="organizer">
              <span>Organized by</span>
              <strong>{{ match.organizer }}</strong>
            </div>

          </div>

          <div class="formation-promo">

            <div class="promo-icon">
              <i class="bi bi-trophy"></i>
            </div>

            <h3>Build Your Teams</h3>

            <p>
              Balance player skills and create competitive teams with Smart Team Assignment.
            </p>

            <RouterLink
              v-if="joined && !isCompleted"
              :to="`/matches/${match.id}/formation`"
            >
              Manage Teams
              <i class="bi bi-arrow-right"></i>
            </RouterLink>

            <span v-else class="promo-hint">
              {{
                isCompleted
                  ? 'This match has been completed.'
                  : 'Join the match to create teams.'
              }}
            </span>

          </div>

        </aside>

      </div>

      <div v-else class="not-found">
        <i class="bi bi-exclamation-circle"></i>
        <h2>Match Not Found</h2>
        <p>This match doesn't exist.</p>

        <RouterLink to="/matches">
          Back to Matches
        </RouterLink>
      </div>

    </div>
  </main>

  <Footer />
</template>

<style scoped>
.match-details-page {
  min-height: 100vh;
  background: #101810;
  color: #fff;
  padding: 45px 0 80px;
}

.back-link {
  display: inline-flex;
  gap: 9px;
  align-items: center;
  color: #A7B3A8;
  text-decoration: none;
  margin-bottom: 25px;
}

.back-link:hover {
  color: #39D353;
}

.details-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 340px;
  gap: 25px;
  align-items: start;
}

.details-main {
  min-width: 0;
}

.details-banner {
  position: relative;
  min-height: 270px;
  display: flex;
  align-items: flex-end;
  padding: 30px;
  overflow: hidden;
  border-radius: 16px;
  background:
    linear-gradient(90deg, rgba(16, 24, 16, .95), rgba(16, 24, 16, .2)),
    url('https://images.unsplash.com/photo-1522778119026-d647f0596c20?w=1200') center/cover;
}

.banner-overlay {
  position: absolute;
  inset: 0;
  background: linear-gradient(0deg, rgba(16, 24, 16, .9), transparent);
}

.banner-content {
  position: relative;
  z-index: 1;
}

.level-badge {
  display: inline-block;
  background: #39D353;
  color: #101810;
  font-size: 11px;
  font-weight: 800;
  padding: 7px 12px;
  border-radius: 6px;
}

.banner-content h1 {
  font-size: clamp(26px, 4vw, 38px);
  font-weight: 800;
  margin: 14px 0 8px;
}

.banner-content p {
  color: #ddd;
  margin: 0;
}

.details-card {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 14px;
  padding: 25px;
  margin-top: 22px;
}

.details-card h2 {
  font-size: 20px;
  font-weight: 750;
  margin-bottom: 15px;
}

.match-description {
  color: #A7B3A8;
  font-size: 14px;
  line-height: 1.8;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 20px;
  margin-top: 25px;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 13px;
}

.info-item > i {
  color: #39D353;
  font-size: 22px;
}

.info-item div {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.info-item span {
  color: #758278;
  font-size: 12px;
}

.info-item strong {
  font-size: 13px;
}

.card-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-heading p {
  color: #A7B3A8;
  font-size: 13px;
}

.players-count {
  color: #39D353;
  font-weight: 800;
}

.players-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
  margin-top: 20px;
}

.player-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 7px;
  background: #263329;
  border-radius: 10px;
  padding: 15px 8px;
}

.player-avatar {
  width: 45px;
  height: 45px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  background: #354438;
  color: #39D353;
  font-weight: 800;
  font-size: 18px;
}

.player-item strong {
  font-size: 12px;
}

.player-item span {
  font-size: 10px;
  color: #A7B3A8;
}

.your-join-message {
  color: #39D353;
  margin-top: 20px;
  font-size: 13px;
}

.empty-players {
  color: #A7B3A8;
  margin-top: 20px;
}

.details-sidebar {
  position: sticky;
  top: 25px;
}

.booking-card,
.formation-promo {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 14px;
  padding: 23px;
}

.sidebar-label {
  color: #A7B3A8;
  font-size: 10px;
  letter-spacing: 1.5px;
}

.price {
  display: flex;
  align-items: baseline;
  gap: 8px;
  margin: 15px 0 25px;
}

.price strong {
  font-size: 38px;
  color: #39D353;
}

.price span {
  color: #A7B3A8;
  font-size: 12px;
}

.slots-info > div:first-child {
  display: flex;
  justify-content: space-between;
  margin-bottom: 12px;
}

.slots-info span,
.slots-info strong {
  font-size: 13px;
}

.slots-info strong {
  color: #39D353;
}

.progress-track {
  height: 7px;
  background: #354438;
  border-radius: 10px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: #39D353;
  transition: width .3s;
}

.slots-info small {
  display: block;
  color: #758278;
  margin-top: 9px;
  font-size: 11px;
}

.join-btn,
.leave-btn,
.formation-btn {
  width: 100%;
  margin-top: 22px;
  padding: 13px;
  border-radius: 9px;
  font-weight: 750;
  font-size: 13px;
  text-align: center;
}

.join-btn {
  background: #39D353;
  border: none;
  color: #101810;
  cursor: pointer;
}

.join-btn:disabled,
.leave-btn:disabled {
  opacity: .5;
  cursor: not-allowed;
}

.leave-btn {
  background: transparent;
  border: 1px solid #d9534f;
  color: #ff7777;
  cursor: pointer;
}

.formation-btn {
  display: block;
  text-decoration: none;
  background: #263329;
  border: 1px solid #39D353;
  color: #39D353;
  transition: .2s;
}

.formation-btn:hover {
  background: #39D353;
  color: #101810;
}

.organizer {
  display: flex;
  flex-direction: column;
  gap: 6px;
  margin-top: 22px;
  padding-top: 18px;
  border-top: 1px solid #354438;
}

.organizer span {
  color: #758278;
  font-size: 11px;
}

.organizer strong {
  font-size: 13px;
}

.organizer-message {
  color: #39D353;
  font-size: 12px;
  margin-top: 20px;
}

.organizer-message i {
  margin-right: 5px;
}

.end-match-btn {
  width: 100%;
  margin-top: 18px;
  padding: 13px;
  border: 1px solid #ff7777;
  border-radius: 9px;
  background: transparent;
  color: #ff7777;
  font-weight: 750;
  cursor: pointer;
}

.completed-message {
  margin-top: 18px;
  padding: 12px;
  border-radius: 9px;
  background: #263329;
  color: #39D353;
  text-align: center;
  font-weight: 700;
  font-size: 13px;
}

.formation-promo {
  margin-top: 18px;
}

.promo-icon {
  color: #39D353;
  font-size: 28px;
}

.formation-promo h3 {
  font-size: 17px;
  font-weight: 750;
  margin: 12px 0;
}

.formation-promo p {
  color: #A7B3A8;
  font-size: 12px;
  line-height: 1.7;
}

.formation-promo a {
  display: inline-block;
  color: #39D353;
  text-decoration: none;
  font-size: 12px;
  font-weight: 750;
}

.promo-hint {
  color: #758278;
  font-size: 12px;
}

.loading-state,
.not-found {
  text-align: center;
  padding: 100px 20px;
}

.loading-state p {
  color: #A7B3A8;
  margin-top: 15px;
}

.not-found > i {
  color: #39D353;
  font-size: 45px;
}

.not-found h2 {
  margin: 15px 0;
}

.not-found p {
  color: #A7B3A8;
}

.not-found a {
  color: #39D353;
}

@media (max-width: 992px) {
  .details-layout {
    grid-template-columns: 1fr;
  }

  .details-sidebar {
    position: static;
  }
}

@media (max-width: 576px) {
  .info-grid {
    grid-template-columns: 1fr;
  }

  .players-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .details-banner {
    min-height: 220px;
    padding: 20px;
  }
}
</style>
