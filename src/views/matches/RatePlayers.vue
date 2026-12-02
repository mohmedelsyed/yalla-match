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
const ratings = ref([])
const selectedPlayer = ref(null)
const message = ref('')
const error = ref('')
const loading = ref(true)
const submitting = ref(false)

const categories = [
  { key: 'passing', label: 'Passing' },
  { key: 'shooting', label: 'Shooting' },
  { key: 'teamwork', label: 'Teamwork' },
  { key: 'ballControl', label: 'Ball Control' },
  { key: 'sportsmanship', label: 'Sportsmanship' }
]

const scores = ref({
  passing: 5,
  shooting: 5,
  teamwork: 5,
  ballControl: 5,
  sportsmanship: 5
})

const playersToRate = computed(() => {
  if (!match.value || !currentUser) return []

  return (match.value.players || []).filter(player =>
    String(player.id) !== String(currentUser.id)
  )
})

function hasRated(playerId) {
  return ratings.value.some(rating =>
    String(rating.from_player_id) === String(currentUser.id) &&
    String(rating.to_player_id) === String(playerId)
  )
}

function selectPlayer(player) {
  selectedPlayer.value = player

  scores.value = {
    passing: 5,
    shooting: 5,
    teamwork: 5,
    ballControl: 5,
    sportsmanship: 5
  }

  message.value = ''
  error.value = ''
}

function averageRating(playerId) {
  const playerRatings = ratings.value.filter(rating =>
    String(rating.to_player_id) === String(playerId)
  )

  if (!playerRatings.length) return null

  const total = playerRatings.reduce((sum, rating) => {
    return sum +
      rating.passing +
      rating.shooting +
      rating.teamwork +
      rating.ball_control +
      rating.sportsmanship
  }, 0)

  return (total / (playerRatings.length * 5)).toFixed(1)
}

async function readResponse(response) {
  const data = await response.json().catch(() => {
    throw new Error('The server returned an invalid response.')
  })

  if (!response.ok || !data.success) {
    throw new Error(data.message || 'Something went wrong.')
  }

  return data
}

async function loadRatings() {
  ratings.value = []

  if (!match.value) return

  const players = match.value.players || []

  const results = await Promise.all(
    players.map(async player => {
      const response = await fetch(
        `${API_URL}/matches/${match.value.id}/ratings/${player.id}`
      )

      const data = await readResponse(response)
      return data.ratings || []
    })
  )

  ratings.value = results.flat()
}

async function loadMatch() {
  loading.value = true
  error.value = ''

  try {
    const response = await fetch(`${API_URL}/matches`)
    const data = await readResponse(response)

    match.value = data.matches.find(
      item => String(item.id) === String(route.params.id)
    ) || null

    if (!match.value) {
      return
    }

    match.value.players = Array.isArray(match.value.players)
      ? match.value.players
      : []

    await loadRatings()

  } catch (err) {
    error.value = err.message || 'Could not load match data.'
  } finally {
    loading.value = false
  }
}

async function submitRating() {
  error.value = ''
  message.value = ''

  if (!currentUser) {
    error.value = 'Please log in first.'
    return
  }

  if (!selectedPlayer.value || !match.value || submitting.value) {
    return
  }

  if (hasRated(selectedPlayer.value.id)) {
    error.value = 'You have already rated this player.'
    return
  }

  submitting.value = true

  try {
    const response = await fetch(
      `${API_URL}/matches/${match.value.id}/rate`,
      {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          from_player_id: currentUser.id,
          to_player_id: selectedPlayer.value.id,
          passing: scores.value.passing,
          shooting: scores.value.shooting,
          teamwork: scores.value.teamwork,
          ball_control: scores.value.ballControl,
          sportsmanship: scores.value.sportsmanship
        })
      }
    )

    await readResponse(response)

    message.value = 'Your rating has been saved successfully!'
    selectedPlayer.value = null

    await loadRatings()

  } catch (err) {
    error.value = err.message || 'Could not save rating.'
  } finally {
    submitting.value = false
  }
}

onMounted(loadMatch)
</script>

<template>
  <Navbar />

  <main class="rating-page">
    <div class="container">
      <div class="page-heading">
        <span class="eyebrow">PLAYER COMMUNITY</span>
        <h1>Rate <span>Players</span></h1>
        <p>Share your feedback and help players improve their game.</p>
      </div>

      <div v-if="loading" class="status-card">
        Loading match...
      </div>

      <div v-else-if="!match" class="status-card">
        <h3>Match not found</h3>
        <p>This match could not be found in your saved matches.</p>
        <RouterLink to="/matches" class="back-btn">Back to Matches</RouterLink>
      </div>

      <div v-else-if="match.status?.toLowerCase() !== 'completed'" class="status-card">
        <h3>Ratings are not available yet</h3>
        <p>You can rate players after the match has been completed.</p>
        <RouterLink :to="`/matches/${match.id}`" class="back-btn">
          Back to Match
        </RouterLink>
      </div>

      <template v-else>
        <section class="match-card">
          <div>
            <span class="match-label">COMPLETED MATCH</span>
            <h2>{{ match.title }}</h2>
            <p>{{ match.location || 'Location not specified' }}</p>
          </div>
          <span class="completed-badge">Completed</span>
        </section>

        <div v-if="!currentUser" class="status-card">
          Please log in to rate players.
        </div>

        <div v-else-if="!match.players?.some(player => String(player.id) === String(currentUser.id))"
          class="status-card">
          You must have participated in this match to rate its players.
        </div>

        <div v-else class="rating-layout">
          <section class="players-section">
            <h3>Players</h3>
            <p class="section-description">Select a player to submit your rating.</p>

            <div v-if="playersToRate.length === 0" class="empty-state">
              No other players are available to rate.
            </div>

            <div v-for="player in playersToRate" :key="player.id" class="player-card"
              :class="{ active: selectedPlayer?.id === player.id }">
              <div class="player-info">
                <div class="player-avatar">
                  {{ (player.name || 'P').charAt(0).toUpperCase() }}
                </div>
                <div>
                  <h4>{{ player.name }}</h4>
                  <span>Community rating: {{ averageRating(player.id) || 'Not rated' }}</span>
                </div>
              </div>

              <div class="player-action">
                <span v-if="hasRated(player.id)" class="rated-label">
                  <i class="bi bi-check-circle-fill"></i> Rated
                </span>
                <button v-else class="rate-btn" @click="selectPlayer(player)">
                  {{ selectedPlayer?.id === player.id ? 'Selected' : 'Rate Player' }}
                </button>
              </div>
            </div>
          </section>

          <section v-if="selectedPlayer" class="rating-form">
            <h3>Rate {{ selectedPlayer.name }}</h3>
            <p class="section-description">Choose a score from 1 to 5 for each category.</p>

            <div v-for="category in categories" :key="category.key" class="category-row">
              <div>
                <strong>{{ category.label }}</strong>
                <span>{{ scores[category.key] }} / 5</span>
              </div>

              <div class="score-options">
                <button v-for="score in 5" :key="score" type="button" :class="{ chosen: scores[category.key] >= score }"
                  @click="scores[category.key] = score">
                  ★
                </button>
              </div>
            </div>

            <button class="submit-btn" @click="submitRating">
              Submit Rating
            </button>
          </section>
        </div>

        <p v-if="message" class="success-message">{{ message }}</p>
        <p v-if="error" class="error-message">{{ error }}</p>

        <RouterLink :to="`/matches/${match.id}`" class="back-link">
          <i class="bi bi-arrow-left"></i> Back to Match
        </RouterLink>
      </template>
    </div>
  </main>

  <Footer />
</template>

<style scoped>
.rating-page {
  min-height: 80vh;
  padding: 65px 0 85px;
  background: #101810;
  color: #f4f7f4;
}

.page-heading {
  margin-bottom: 35px;
}

.eyebrow,
.match-label {
  color: #39d353;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 2px;
}

.page-heading h1 {
  margin: 12px 0;
  font-size: clamp(32px, 5vw, 48px);
  font-weight: 800;
}

.page-heading h1 span {
  color: #39d353;
}

.page-heading p,
.section-description {
  color: #a7b3a8;
}

.match-card,
.status-card,
.players-section,
.rating-form {
  padding: 25px;
  border: 1px solid #354438;
  border-radius: 16px;
  background: #1c261f;
}

.match-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 25px;
}

.match-card h2 {
  margin: 10px 0 5px;
  font-size: 23px;
}

.match-card p {
  margin: 0;
  color: #a7b3a8;
}

.completed-badge,
.rated-label {
  color: #39d353;
  font-weight: 700;
}

.rating-layout {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 22px;
  align-items: start;
}

.players-section h3,
.rating-form h3 {
  margin-bottom: 8px;
  font-weight: 700;
}

.player-card {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 15px;
  margin-top: 13px;
  border: 1px solid #354438;
  border-radius: 12px;
  background: #101810;
}

.player-card.active {
  border-color: #39d353;
}

.player-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.player-avatar {
  display: grid;
  place-items: center;
  width: 42px;
  height: 42px;
  border-radius: 50%;
  background: #354438;
  color: #39d353;
  font-weight: 800;
}

.player-info h4 {
  margin: 0 0 5px;
  font-size: 15px;
}

.player-info span {
  color: #a7b3a8;
  font-size: 12px;
}

.rate-btn,
.submit-btn,
.back-btn {
  padding: 10px 15px;
  border: 0;
  border-radius: 8px;
  background: #39d353;
  color: #101810;
  font-weight: 700;
  text-decoration: none;
  cursor: pointer;
}

.category-row {
  padding: 17px 0;
  border-bottom: 1px solid #354438;
}

.category-row>div:first-child {
  display: flex;
  justify-content: space-between;
  margin-bottom: 10px;
}

.category-row span {
  color: #39d353;
  font-weight: 700;
}

.score-options {
  display: flex;
  gap: 8px;
}

.score-options button {
  border: 0;
  background: transparent;
  color: #657267;
  font-size: 28px;
  cursor: pointer;
}

.score-options button.chosen {
  color: #39d353;
}

.submit-btn {
  width: 100%;
  margin-top: 22px;
}

.status-card {
  text-align: center;
  padding: 35px 20px;
}

.status-card p {
  color: #a7b3a8;
}

.success-message {
  margin-top: 20px;
  color: #39d353;
}

.error-message {
  margin-top: 20px;
  color: #ff7777;
}

.back-link {
  display: inline-block;
  margin-top: 25px;
  color: #39d353;
  text-decoration: none;
}

.empty-state {
  padding: 20px 0;
  color: #a7b3a8;
}

@media (max-width: 768px) {
  .rating-layout {
    grid-template-columns: 1fr;
  }

  .match-card,
  .player-card {
    align-items: flex-start;
  }

  .player-card {
    flex-direction: column;
  }
}
</style>
