<script setup>
import { ref, computed } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import { getCurrentUser } from '../../data/auth'

const route = useRoute()
const currentUser = getCurrentUser()

// Demo matches
const existingMatches = [
  {
    id: 1,
    title: 'Friday Night Match',
    location: 'New Cairo, Egypt',
    date: 'Friday, November 28',
    time: '08:00 PM',
    level: 'Intermediate',
    format: '5 vs 5',
    price: 50,
    maxPlayers: 10,
    playersJoined: 8,
    pitchName: 'Green Arena',
    description: 'Join us for an exciting football night. Meet new players, enjoy competitive football and have fun!',
    organizer: 'Ahmed Mohamed',
    players: [
      { id: 1, name: 'Ahmed', avatar: 'A', skill: 85 },
      { id: 2, name: 'Omar', avatar: 'O', skill: 80 },
      { id: 3, name: 'Ali', avatar: 'A', skill: 90 },
      { id: 4, name: 'Youssef', avatar: 'Y', skill: 75 },
      { id: 5, name: 'Khaled', avatar: 'K', skill: 70 },
      { id: 6, name: 'Mostafa', avatar: 'M', skill: 82 },
      { id: 7, name: 'Hassan', avatar: 'H', skill: 78 },
      { id: 8, name: 'You', avatar: 'Y', skill: 88 }
    ]
  },
  {
    id: 2,
    title: 'Weekend Football',
    location: 'Nasr City, Egypt',
    date: 'Saturday, November 29',
    time: '06:00 PM',
    level: 'Beginner',
    format: '5 vs 5',
    price: 40,
    maxPlayers: 10,
    playersJoined: 6,
    pitchName: 'Elite Football',
    description: 'A friendly match for everyone. Beginners are welcome!',
    organizer: 'Mohamed Ali',
    players: [
      { id: 1, name: 'Mohamed', avatar: 'M', skill: 65 },
      { id: 2, name: 'Omar', avatar: 'O', skill: 60 },
      { id: 3, name: 'Ali', avatar: 'A', skill: 70 },
      { id: 4, name: 'Youssef', avatar: 'Y', skill: 55 },
      { id: 5, name: 'Khaled', avatar: 'K', skill: 68 },
      { id: 6, name: 'You', avatar: 'Y', skill: 72 }
    ]
  },
  {
    id: 3,
    title: 'Champions Match',
    location: 'Damietta, Egypt',
    date: 'Sunday, November 30',
    time: '09:00 PM',
    level: 'Advanced',
    format: '5 vs 5',
    price: 60,
    maxPlayers: 10,
    playersJoined: 9,
    pitchName: 'Champions Field',
    description: 'A competitive match for experienced football players.',
    organizer: 'Omar Hassan',
    players: [
      { id: 1, name: 'Omar', avatar: 'O', skill: 95 },
      { id: 2, name: 'Ahmed', avatar: 'A', skill: 90 },
      { id: 3, name: 'Ali', avatar: 'A', skill: 88 },
      { id: 4, name: 'Hassan', avatar: 'H', skill: 85 },
      { id: 5, name: 'Khaled', avatar: 'K', skill: 92 },
      { id: 6, name: 'Mostafa', avatar: 'M', skill: 87 },
      { id: 7, name: 'Youssef', avatar: 'Y', skill: 89 },
      { id: 8, name: 'Ebrahim', avatar: 'E', skill: 83 },
      { id: 9, name: 'You', avatar: 'Y', skill: 91 }
    ]
  }
]

// Read saved matches
function getSavedMatches() {
  try {
    const data = JSON.parse(
      localStorage.getItem('yalla_match_matches') || '[]'
    )

    return Array.isArray(data) ? data : []
  } catch {
    return []
  }
}

const savedMatches = getSavedMatches()

const formattedSavedMatches = savedMatches.map(item => ({
  ...item,
  players: Array.isArray(item.players) ? item.players : [],
  playersJoined: Array.isArray(item.players)
    ? item.players.length
    : (item.playersJoined || 0)
}))

const matches = ref([
  ...formattedSavedMatches,
  ...existingMatches.filter(
    demo => !formattedSavedMatches.some(
      saved => String(saved.id) === String(demo.id)
    )
  )
])

// Current match
const match = computed(() =>
  matches.value.find(
    item => String(item.id) === String(route.params.id)
  )
)

// Check current player
function isCurrentPlayer(player) {
  if (!currentUser || !player) return false

  return (
    (currentUser.id &&
      String(player.id) === String(currentUser.id)) ||
    player.name === currentUser.name
  )
}

// Check if current user is organizer
const isOrganizer = computed(() => {
  return Boolean(
    match.value &&
    currentUser &&
    match.value.organizer === currentUser.name
  )
})

// Check if current user joined
const joined = computed(() => {
  if (!match.value || !currentUser) return false

  return match.value.players.some(isCurrentPlayer)
})

// Remaining slots
const remainingSlots = computed(() => {
  if (!match.value) return 0

  return Math.max(
    0,
    match.value.maxPlayers - match.value.players.length
  )
})

// Progress
const progress = computed(() => {
  if (!match.value || !match.value.maxPlayers) return 0

  return Math.min(
    100,
    (match.value.players.length / match.value.maxPlayers) * 100
  )
})

// Save changes
function saveMatchChanges() {
  if (!match.value) return

  const saved = getSavedMatches()

  const updatedMatch = {
    ...match.value,
    playersJoined: match.value.players.length,
    players: match.value.players
  }

  const index = saved.findIndex(
    item => String(item.id) === String(match.value.id)
  )

  if (index !== -1) {
    saved[index] = updatedMatch
  } else {
    saved.push(updatedMatch)
  }

  localStorage.setItem(
    'yalla_match_matches',
    JSON.stringify(saved)
  )
}

// Join match
function joinMatch() {
  if (!match.value || joined.value) return

  if (!currentUser) {
    alert('Please login before joining a match.')
    return
  }

  if (remainingSlots.value <= 0) {
    alert('This match is full.')
    return
  }

  const alreadyJoined = match.value.players.some(isCurrentPlayer)

  if (alreadyJoined) return

  const playerName = currentUser.name || 'Player'

  const newPlayer = {
    id: currentUser.id || Date.now(),
    name: playerName,
    avatar: playerName.charAt(0).toUpperCase(),
    skill: Number(currentUser.skill) || 50,
    position: currentUser.position || 'Player',
    isFriend: false
  }

  match.value.players.push(newPlayer)
  match.value.playersJoined = match.value.players.length

  saveMatchChanges()
}

// Leave match

function leaveMatch() {
  if (!match.value || !joined.value || !currentUser) return

  const playerIndex = match.value.players.findIndex(isCurrentPlayer)

  if (playerIndex === -1) {
    alert('You are not registered in this match.')
    return
  }

  match.value.players.splice(playerIndex, 1)
  match.value.playersJoined = match.value.players.length

  saveMatchChanges()
}

</script>

<template>
  <Navbar />

  <main class="match-details-page">
    <div class="container">

      <RouterLink to="/matches" class="back-link">
        <i class="bi bi-arrow-left"></i>
        Back to Matches
      </RouterLink>

      <div v-if="match" class="details-layout">

        <!-- Main Details -->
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

          <!-- Players -->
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

            <div class="players-grid">

              <div v-for="player in match.players" :key="player.id" class="player-item">
                <div class="player-avatar">
                  {{ player.avatar }}
                </div>

                <strong>{{ player.name }}</strong>

                <span>Skill {{ player.skill }}</span>
              </div>

            </div>

            <div v-if="joined" class="your-join-message">
              <i class="bi bi-check-circle-fill"></i>
              You have joined this match!
            </div>

          </div>

        </section>

        <!-- Sidebar -->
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
                <div class="progress-fill" :style="{ width: `${progress}%` }"></div>
              </div>

              <small>
                {{ match.playersJoined }}
                players joined out of {{ match.maxPlayers }}
              </small>

            </div>

            <button v-if="!joined" class="join-btn" :disabled="remainingSlots <= 0" @click="joinMatch">
              {{ remainingSlots > 0 ? 'Join Match' : 'Match Full' }}
              <i class="bi bi-arrow-right"></i>
            </button>

            <button v-else-if="joined" class="leave-btn" @click="leaveMatch">
              Leave Match
            </button>

            <div v-if="isOrganizer"
             class="organizer-message">
              <i class="bi bi-star-fill"></i>
              You are the match organizer
            </div>

            <RouterLink v-if="joined" :to="`/matches/${match.id}/formation`" class="formation-btn">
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

            <RouterLink v-if="joined" :to="`/matches/${match.id}/formation`">
              Manage Teams
              <i class="bi bi-arrow-right"></i>
            </RouterLink>

            <span v-else class="promo-hint">
              Join the match to create teams.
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

.info-item>i {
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

.slots-info>div:first-child {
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
}

.join-btn:disabled {
  opacity: .5;
  cursor: not-allowed;
}

.leave-btn {
  background: transparent;
  border: 1px solid #d9534f;
  color: #ff7777;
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

.not-found {
  text-align: center;
  padding: 100px 20px;
}

.not-found>i {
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
