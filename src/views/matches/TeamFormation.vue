
<script setup>
import { ref, computed } from 'vue'
import { useRoute, RouterLink } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'

const route = useRoute()
const matchId = Number(route.params.id)

// Read saved matches
function getSavedMatches() {
  try {
    return JSON.parse(
      localStorage.getItem('yalla_match_matches') || '[]'
    )
  } catch {
    return []
  }
}

const savedMatches = getSavedMatches()

const existingMatch = savedMatches.find(
  match => Number(match.id) === matchId
)

// Demo players
const demoPlayers = [
  { id: 1, name: 'You', position: 'Forward', skill: 85, avatar: 'Y', isFriend: true },
  { id: 2, name: 'Ahmed', position: 'Midfielder', skill: 78, avatar: 'A', isFriend: true },
  { id: 3, name: 'Omar', position: 'Defender', skill: 72, avatar: 'O', isFriend: false },
  { id: 4, name: 'Mohamed', position: 'Goalkeeper', skill: 80, avatar: 'M', isFriend: false },
  { id: 5, name: 'Ali', position: 'Forward', skill: 90, avatar: 'A', isFriend: false },
  { id: 6, name: 'Youssef', position: 'Midfielder', skill: 68, avatar: 'Y', isFriend: false },
  { id: 7, name: 'Khaled', position: 'Defender', skill: 75, avatar: 'K', isFriend: false },
  { id: 8, name: 'Mostafa', position: 'Forward', skill: 82, avatar: 'M', isFriend: false },
  { id: 9, name: 'Hassan', position: 'Midfielder', skill: 70, avatar: 'H', isFriend: false },
  { id: 10, name: 'Ebrahim', position: 'Defender', skill: 65, avatar: 'E', isFriend: false }
]

// Prepare players
function preparePlayers() {
  const matchPlayers = Array.isArray(existingMatch?.players)
    ? existingMatch.players
    : []

  const formattedPlayers = matchPlayers.map((player, index) => ({
    id: player.id ?? `saved-${index}`,
    name: player.name || 'Player',
    position: player.position || 'Player',
    skill: Number(player.skill) || 50,
    avatar: player.avatar || (player.name || 'P').charAt(0).toUpperCase(),
    isFriend: Boolean(player.isFriend)
  }))

  if (formattedPlayers.length < 10) {
    const demoToAdd = demoPlayers.filter(
      demo => !formattedPlayers.some(
        saved => saved.name === demo.name
      )
    )

    formattedPlayers.push(
      ...demoToAdd.slice(0, 10 - formattedPlayers.length).map(player => ({
        ...player,
        id: `demo-${player.id}`
      }))
    )
  }

  return formattedPlayers
}

const players = ref(preparePlayers())

// Selected friends
const selectedFriends = ref(
  players.value
    .filter(player => player.isFriend)
    .map(player => player.id)
)

// Restore saved teams
const teamA = ref(
  Array.isArray(existingMatch?.teamA) ? existingMatch.teamA : []
)

const teamB = ref(
  Array.isArray(existingMatch?.teamB) ? existingMatch.teamB : []
)

// Page states
const teamsGenerated = ref(
  teamA.value.length > 0 && teamB.value.length > 0
)

const confirmed = ref(
  Boolean(existingMatch?.teamA?.length && existingMatch?.teamB?.length)
)

const activeMode = ref(
  teamsGenerated.value ? 'smart' : ''
)

const message = ref('')

// Match information
const matchTitle = computed(() => {
  return existingMatch?.title || 'Football Match'
})

const matchFormat = computed(() => {
  return existingMatch?.format || '5 vs 5'
})

const playerCount = computed(() => players.value.length)

// Team averages
const averageA = computed(() => {
  if (!teamA.value.length) return 0

  return Math.round(
    teamA.value.reduce((sum, player) => sum + Number(player.skill || 0), 0) /
    teamA.value.length
  )
})

const averageB = computed(() => {
  if (!teamB.value.length) return 0

  return Math.round(
    teamB.value.reduce((sum, player) => sum + Number(player.skill || 0), 0) /
    teamB.value.length
  )
})

// Skill difference
const skillDifference = computed(() => {
  return Math.abs(averageA.value - averageB.value)
})

// Toggle friend selection
function toggleFriend(playerId) {
  if (confirmed.value) return

  if (selectedFriends.value.includes(playerId)) {
    selectedFriends.value = selectedFriends.value.filter(
      id => id !== playerId
    )
  } else {
    selectedFriends.value.push(playerId)
  }
}

// Smart Team Assignment
function generateTeams() {
  if (confirmed.value) return

  if (players.value.length < 2) {
    message.value = 'You need at least 2 players.'
    return
  }

  teamA.value = []
  teamB.value = []

  const selectedPlayers = players.value.filter(player =>
    selectedFriends.value.includes(player.id)
  )

  const otherPlayers = players.value
    .filter(player => !selectedFriends.value.includes(player.id))
    .sort((a, b) => b.skill - a.skill)

  // Keep selected friends together in Team A
  teamA.value.push(...selectedPlayers)

  // Balance remaining players
  otherPlayers.forEach(player => {
    const skillA = teamA.value.reduce(
      (sum, p) => sum + p.skill, 0
    )

    const skillB = teamB.value.reduce(
      (sum, p) => sum + p.skill, 0
    )

    if (
      teamA.value.length < teamB.value.length ||
      (
        teamA.value.length === teamB.value.length &&
        skillA <= skillB
      )
    ) {
      teamA.value.push(player)
    } else {
      teamB.value.push(player)
    }
  })

  activeMode.value = 'smart'
  teamsGenerated.value = true
  message.value = 'Smart teams generated successfully!'
}

// Quick Assignment
function randomTeams() {
  if (confirmed.value) return

  if (players.value.length < 2) {
    message.value = 'You need at least 2 players.'
    return
  }

  const shuffled = [...players.value]

  for (let i = shuffled.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]]
  }

  teamA.value = []
  teamB.value = []

  shuffled.forEach((player, index) => {
    if (index % 2 === 0) {
      teamA.value.push(player)
    } else {
      teamB.value.push(player)
    }
  })

  activeMode.value = 'manual'
  teamsGenerated.value = true
  message.value = 'Players assigned randomly!'
}

// Swap players
function swapPlayer(player, fromTeam) {
  if (confirmed.value) return

  if (fromTeam === 'A') {
    teamA.value = teamA.value.filter(
      p => p.id !== player.id
    )
    teamB.value.push(player)
  } else {
    teamB.value = teamB.value.filter(
      p => p.id !== player.id
    )
    teamA.value.push(player)
  }

  message.value = 'Player moved successfully!'
}

// Save formation
function saveFormation() {
  const matches = getSavedMatches()

  const matchIndex = matches.findIndex(
    match => Number(match.id) === matchId
  )

  const matchData = {
    ...(matchIndex !== -1 ? matches[matchIndex] : {}),
    id: matchId,
    title: matchTitle.value,
    format: matchFormat.value,
    players: players.value,
    teamA: teamA.value,
    teamB: teamB.value
  }

  if (matchIndex !== -1) {
    matches[matchIndex] = matchData
  } else {
    matches.push(matchData)
  }

  localStorage.setItem(
    'yalla_match_matches',
    JSON.stringify(matches)
  )
}

// Confirm teams
function confirmTeams() {
  if (!teamsGenerated.value) {
    message.value = 'Please generate teams first!'
    return
  }

  if (!teamA.value.length || !teamB.value.length) {
    message.value = 'Both teams must have players!'
    return
  }

  saveFormation()

  confirmed.value = true
  message.value = 'Teams confirmed successfully!'
}

// Reset teams
function resetTeams() {
  if (confirmed.value) return

  teamA.value = []
  teamB.value = []

  teamsGenerated.value = false
  activeMode.value = ''
  message.value = ''

  selectedFriends.value = players.value
    .filter(player => player.isFriend)
    .map(player => player.id)
}
</script>

<template>
  <Navbar />

  <main class="formation-page">
    <div class="container">

      <!-- Header -->
      <div class="formation-header">
        <div>
          <span class="section-label">MATCH ORGANIZATION</span>

          <h1>
            Build Your <span>Dream Team</span>
          </h1>

          <p>
            Create balanced teams and enjoy a fair football experience.
          </p>
        </div>

        <RouterLink :to="`/matches/${matchId}`" class="back-btn">
          <i class="bi bi-arrow-left"></i>
          Back to Match
        </RouterLink>
      </div>

      <!-- Match Info -->
      <div class="match-info">

        <div class="match-info-icon">
          <i class="bi bi-trophy-fill"></i>
        </div>

        <div>
          <h3>{{ matchTitle }}</h3>
          <p>
            {{ matchFormat }} · {{ playerCount }} Players · Team Formation
          </p>
        </div>

        <div class="match-status">
          <span></span>
          Team Formation
        </div>

      </div>

      <!-- Players Selection -->
      <section class="friends-section">

        <div class="section-heading">
          <div>
            <span class="section-label">PLAY TOGETHER</span>
            <h2>Choose Players</h2>
            <p>Select players who should stay together on the same team.</p>
          </div>

          <span class="selected-count">
            {{ selectedFriends.length }} Selected
          </span>
        </div>

        <div v-if="players.length" class="friends-grid">
          <label
            v-for="player in players"
            :key="player.id"
            class="friend-card"
            :class="{ selected: selectedFriends.includes(player.id) }"
          >
            <input
              type="checkbox"
              :value="player.id"
              v-model="selectedFriends"
              :disabled="confirmed"
            />

            <div class="friend-avatar">
              {{ player.avatar }}
            </div>

            <div class="friend-details">
              <h4>{{ player.name }}</h4>
              <span>{{ player.position }}</span>
            </div>

            <i
              class="bi"
              :class="selectedFriends.includes(player.id)
                ? 'bi-check-circle-fill'
                : 'bi-circle'"
            ></i>

          </label>
        </div>

        <div v-else class="friends-note">
          <i class="bi bi-info-circle"></i>
          No players are available in this match yet.
        </div>

        <div class="friends-note">
          <i class="bi bi-info-circle"></i>
          Selected players will be assigned to the same team.
        </div>

      </section>

      <!-- Assignment Mode -->
      <section class="assignment-section">

        <div class="section-heading">
          <div>
            <span class="section-label">TEAM STRATEGY</span>
            <h2>Choose Assignment Mode</h2>
            <p>Decide how you want to organize your teams.</p>
          </div>
        </div>

        <div class="mode-grid">

          <button
            class="mode-card"
            :class="{ active: activeMode === 'smart' }"
            :disabled="confirmed"
            @click="generateTeams"
          >
            <div class="mode-icon">
              <i class="bi bi-cpu"></i>
            </div>

            <h3>Smart Assignment</h3>

            <p>
              Automatically balance teams based on player skill levels.
            </p>

            <span class="mode-action">
              Generate Teams
              <i class="bi bi-arrow-right"></i>
            </span>
          </button>

          <button
            class="mode-card"
            :class="{ active: activeMode === 'manual' }"
            :disabled="confirmed"
            @click="randomTeams"
          >
            <div class="mode-icon">
              <i class="bi bi-people"></i>
            </div>

            <h3>Quick Assignment</h3>

            <p>
              Randomly distribute players and customize teams manually.
            </p>

            <span class="mode-action">
              Randomize Teams
              <i class="bi bi-arrow-right"></i>
            </span>
          </button>

        </div>
      </section>

      <!-- Teams -->
      <section class="teams-section">

        <div class="section-heading">

          <div>
            <span class="section-label">YOUR LINEUP</span>
            <h2>Team Formation</h2>
            <p>Click the swap button to move a player between teams.</p>
          </div>

          <span class="balance-label">
            <i class="bi bi-bar-chart-fill"></i>
            Skill Difference: {{ skillDifference }}
          </span>

        </div>

        <div class="teams-grid">

          <!-- Team A -->
          <div class="team-card team-a">

            <div class="team-header">
              <div>
                <span class="team-label">HOME TEAM</span>
                <h3>Team A</h3>
              </div>

              <div class="team-symbol">
                <i class="bi bi-shield-fill"></i>
              </div>
            </div>

            <div class="team-stats">
              <div>
                <strong>{{ teamA.length }}</strong>
                <span>Players</span>
              </div>

              <div>
                <strong>{{ averageA }}</strong>
                <span>Avg. Skill</span>
              </div>
            </div>

            <div class="players-list">

              <div
                v-for="player in teamA"
                :key="player.id"
                class="team-player"
              >
                <div class="player-avatar">
                  {{ player.avatar }}
                </div>

                <div class="player-info">
                  <h4>{{ player.name }}</h4>
                  <span>{{ player.position }}</span>
                </div>

                <span class="player-skill">
                  {{ player.skill }}
                </span>

                <button
                  class="swap-btn"
                  :disabled="confirmed"
                  title="Move to Team B"
                  @click="swapPlayer(player, 'A')"
                >
                  <i class="bi bi-arrow-right"></i>
                </button>
              </div>

              <div v-if="!teamA.length" class="empty-team">
                No players yet
              </div>

            </div>
          </div>

          <!-- VS -->
          <div class="vs-divider">
            <span>VS</span>
          </div>

          <!-- Team B -->
          <div class="team-card team-b">

            <div class="team-header">
              <div>
                <span class="team-label">AWAY TEAM</span>
                <h3>Team B</h3>
              </div>

              <div class="team-symbol">
                <i class="bi bi-shield-fill"></i>
              </div>
            </div>

            <div class="team-stats">
              <div>
                <strong>{{ teamB.length }}</strong>
                <span>Players</span>
              </div>

              <div>
                <strong>{{ averageB }}</strong>
                <span>Avg. Skill</span>
              </div>
            </div>

            <div class="players-list">

              <div
                v-for="player in teamB"
                :key="player.id"
                class="team-player"
              >
                <div class="player-avatar">
                  {{ player.avatar }}
                </div>

                <div class="player-info">
                  <h4>{{ player.name }}</h4>
                  <span>{{ player.position }}</span>
                </div>

                <span class="player-skill">
                  {{ player.skill }}
                </span>

                <button
                  class="swap-btn"
                  :disabled="confirmed"
                  title="Move to Team A"
                  @click="swapPlayer(player, 'B')"
                >
                  <i class="bi bi-arrow-left"></i>
                </button>
              </div>

              <div v-if="!teamB.length" class="empty-team">
                No players yet
              </div>

            </div>
          </div>

        </div>
      </section>

      <!-- Confirmation -->
      <div class="confirmation-section">

        <div class="confirmation-info">
          <i class="bi bi-lightbulb"></i>

          <div>
            <h4>Ready for the match?</h4>
            <p>
              Review your teams before confirming the final formation.
            </p>
          </div>
        </div>

        <div class="confirmation-actions">

          <button
            class="reset-btn"
            :disabled="confirmed"
            @click="resetTeams"
          >
            <i class="bi bi-arrow-counterclockwise"></i>
            Reset
          </button>

          <button
            class="confirm-btn"
            :disabled="confirmed"
            @click="confirmTeams"
          >
            <i class="bi bi-check-circle"></i>
            {{ confirmed ? 'Teams Confirmed' : 'Confirm Teams' }}
          </button>

        </div>
      </div>

      <div
        v-if="message"
        class="feedback-message"
        :class="{ success: confirmed }"
      >
        <i
          :class="confirmed
            ? 'bi bi-check-circle-fill'
            : 'bi bi-info-circle-fill'"
        ></i>

        {{ message }}
      </div>

    </div>
  </main>

  <Footer />
</template>

<style scoped>
.formation-page {
  min-height: 100vh;
  background: #101810;
  color: #fff;
  padding: 55px 0 80px;
}

.formation-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  margin-bottom: 35px;
}

.section-label {
  color: #39D353;
  font-size: 12px;
  font-weight: 800;
  letter-spacing: 2px;
}

.formation-header h1 {
  font-size: clamp(30px, 5vw, 46px);
  font-weight: 800;
  margin: 10px 0;
}

.formation-header h1 span {
  color: #39D353;
}

.formation-header p,
.section-heading p {
  color: #A7B3A8;
  margin: 0;
}

.back-btn {
  color: #fff;
  border: 1px solid #354438;
  border-radius: 10px;
  padding: 12px 18px;
  text-decoration: none;
  white-space: nowrap;
  transition: .3s;
}

.back-btn:hover {
  border-color: #39D353;
  color: #39D353;
}

.match-info {
  display: flex;
  align-items: center;
  gap: 18px;
  padding: 22px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 15px;
  margin-bottom: 45px;
}

.match-info-icon {
  width: 55px;
  height: 55px;
  background: rgba(57, 211, 83, .12);
  color: #39D353;
  display: grid;
  place-items: center;
  border-radius: 12px;
  font-size: 24px;
}

.match-info h3 {
  font-size: 18px;
  margin: 0 0 5px;
  font-weight: 700;
}

.match-info p {
  color: #A7B3A8;
  margin: 0;
  font-size: 13px;
}

.match-status {
  margin-left: auto;
  color: #39D353;
  font-size: 13px;
}

.match-status span {
  display: inline-block;
  width: 8px;
  height: 8px;
  background: #39D353;
  border-radius: 50%;
  margin-right: 7px;
}

.friends-section,
.assignment-section,
.teams-section {
  margin-bottom: 48px;
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  margin-bottom: 22px;
}

.section-heading h2 {
  font-size: 25px;
  font-weight: 750;
  margin: 7px 0;
}

.selected-count,
.balance-label {
  color: #39D353;
  background: rgba(57, 211, 83, .1);
  border: 1px solid rgba(57, 211, 83, .25);
  padding: 9px 13px;
  border-radius: 8px;
  font-size: 12px;
  white-space: nowrap;
}

.friends-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 13px;
}

.friend-card {
  display: flex;
  align-items: center;
  gap: 12px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 12px;
  padding: 15px;
  cursor: pointer;
  transition: .25s;
}

.friend-card:hover,
.friend-card.selected {
  border-color: #39D353;
  background: #202D23;
}

.friend-card input {
  accent-color: #39D353;
}

.friend-avatar,
.player-avatar {
  width: 40px;
  height: 40px;
  display: grid;
  place-items: center;
  background: #354438;
  color: #39D353;
  border-radius: 50%;
  font-weight: 800;
}

.friend-details {
  flex: 1;
  min-width: 0;
}

.friend-details h4,
.player-info h4 {
  font-size: 14px;
  font-weight: 700;
  margin: 0 0 4px;
}

.friend-details span,
.player-info span {
  color: #A7B3A8;
  font-size: 11px;
}

.friend-card > i {
  color: #39D353;
}

.friends-note {
  margin-top: 15px;
  color: #A7B3A8;
  font-size: 13px;
}

.friends-note i {
  color: #39D353;
  margin-right: 7px;
}

.mode-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 18px;
}

.mode-card {
  text-align: left;
  background: #1C261F;
  color: #fff;
  border: 1px solid #354438;
  border-radius: 14px;
  padding: 25px;
  transition: .3s;
}

.mode-card:hover,
.mode-card.active {
  border-color: #39D353;
  background: #202D23;
  transform: translateY(-3px);
}

.mode-card:disabled {
  cursor: not-allowed;
  opacity: .7;
}

.mode-icon {
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  background: rgba(57, 211, 83, .12);
  color: #39D353;
  font-size: 22px;
  border-radius: 10px;
  margin-bottom: 17px;
}

.mode-card h3 {
  font-size: 18px;
  font-weight: 750;
}

.mode-card p {
  color: #A7B3A8;
  font-size: 13px;
  line-height: 1.7;
  min-height: 45px;
}

.mode-action {
  color: #39D353;
  font-size: 13px;
  font-weight: 700;
}

.mode-action i {
  margin-left: 7px;
}

.teams-grid {
  display: grid;
  grid-template-columns: 1fr 55px 1fr;
  align-items: center;
  gap: 15px;
}

.team-card {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 15px;
  overflow: hidden;
}

.team-a {
  border-top: 3px solid #39D353;
}

.team-b {
  border-top: 3px solid #3E9BFF;
}

.team-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 22px;
  border-bottom: 1px solid #354438;
}

.team-label {
  font-size: 10px;
  letter-spacing: 1.5px;
  color: #A7B3A8;
}

.team-header h3 {
  font-size: 23px;
  font-weight: 800;
  margin: 5px 0 0;
}

.team-symbol {
  font-size: 30px;
  color: #39D353;
}

.team-b .team-symbol {
  color: #3E9BFF;
}

.team-stats {
  display: flex;
  padding: 17px 22px;
  gap: 35px;
  border-bottom: 1px solid #354438;
}

.team-stats div {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.team-stats strong {
  font-size: 21px;
}

.team-stats span {
  color: #A7B3A8;
  font-size: 11px;
}

.players-list {
  padding: 10px 18px;
}

.team-player {
  display: flex;
  align-items: center;
  gap: 11px;
  padding: 12px 0;
  border-bottom: 1px solid #354438;
}

.team-player:last-child {
  border-bottom: none;
}

.player-avatar {
  flex-shrink: 0;
}

.player-info {
  flex: 1;
  min-width: 0;
}

.player-skill {
  color: #39D353;
  font-size: 13px;
  font-weight: 800;
}

.swap-btn {
  width: 32px;
  height: 32px;
  border: 1px solid #354438;
  border-radius: 8px;
  color: #A7B3A8;
  background: transparent;
  transition: .2s;
}

.swap-btn:hover:not(:disabled) {
  background: #39D353;
  border-color: #39D353;
  color: #101810;
}

.swap-btn:disabled {
  opacity: .4;
  cursor: not-allowed;
}

.empty-team {
  padding: 25px;
  text-align: center;
  color: #758278;
}

.vs-divider {
  display: grid;
  place-items: center;
}

.vs-divider span {
  width: 43px;
  height: 43px;
  display: grid;
  place-items: center;
  background: #263329;
  border: 1px solid #354438;
  border-radius: 50%;
  color: #39D353;
  font-size: 12px;
  font-weight: 800;
}

.confirmation-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 20px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 14px;
  padding: 22px;
}

.confirmation-info {
  display: flex;
  align-items: center;
  gap: 15px;
}

.confirmation-info > i {
  font-size: 25px;
  color: #39D353;
}

.confirmation-info h4 {
  font-size: 15px;
  font-weight: 750;
  margin-bottom: 5px;
}

.confirmation-info p {
  color: #A7B3A8;
  font-size: 12px;
  margin: 0;
}

.confirmation-actions {
  display: flex;
  gap: 10px;
}

.reset-btn,
.confirm-btn {
  padding: 12px 17px;
  border-radius: 9px;
  font-size: 13px;
  font-weight: 700;
  transition: .2s;
}

.reset-btn {
  color: #fff;
  background: transparent;
  border: 1px solid #354438;
}

.confirm-btn {
  color: #101810;
  background: #39D353;
  border: 1px solid #39D353;
}

.reset-btn:disabled,
.confirm-btn:disabled {
  opacity: .5;
  cursor: not-allowed;
}

.confirm-btn:hover:not(:disabled) {
  background: #2DBB46;
}

.feedback-message {
  margin-top: 18px;
  padding: 15px;
  background: rgba(255, 190, 50, .1);
  color: #ffc95c;
  border-radius: 10px;
  font-size: 14px;
}

.feedback-message.success {
  background: rgba(57, 211, 83, .1);
  color: #39D353;
}

@media (max-width: 992px) {
  .friends-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .teams-grid {
    grid-template-columns: 1fr;
  }

  .vs-divider {
    padding: 5px;
  }
}

@media (max-width: 576px) {
  .formation-header,
  .section-heading,
  .confirmation-section {
    align-items: flex-start;
    flex-direction: column;
  }

  .match-info {
    flex-wrap: wrap;
  }

  .match-status {
    margin-left: 0;
    width: 100%;
  }

  .friends-grid,
  .mode-grid {
    grid-template-columns: 1fr;
  }

  .confirmation-actions {
    width: 100%;
  }

  .confirmation-actions button {
    flex: 1;
  }
}
</style>
