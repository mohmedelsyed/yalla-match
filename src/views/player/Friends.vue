
<script setup>
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import { getCurrentUser } from '../../data/auth.js'

const API_URL = 'http://127.0.0.1:5000'

const currentUser = getCurrentUser()

const users = ref([])
const friends = ref([])
const receivedRequests = ref([])
const sentRequests = ref([])

const searchQuery = ref('')
const loading = ref(false)
const error = ref('')
const feedback = ref('')

const myId = String(currentUser?.id ?? '')

const myFriends = computed(() => friends.value)

const searchedPlayers = computed(() => {
  const query = searchQuery.value.trim().toLowerCase()

  if (!query) return []

  return users.value.filter(user => {
    if (String(user.id) === myId) return false

    const searchableText = [
      user.name,
      user.email,
      user.location,
      user.position
    ].filter(Boolean).join(' ').toLowerCase()

    return searchableText.includes(query)
  })
})

function getPlayerStatus(player) {
  const id = String(player.id)

  if (friends.value.some(friend => String(friend.id) === id)) {
    return 'friend'
  }

  if (receivedRequests.value.some(request => String(request.fromId) === id)) {
    return 'received'
  }

  if (sentRequests.value.some(request => String(request.toId) === id)) {
    return 'sent'
  }

  return 'available'
}

const suggestedFriends = computed(() => {
  const friendIds = friends.value.map(user => String(user.id))

  const pendingIds = [
    ...receivedRequests.value.map(request => String(request.fromId)),
    ...sentRequests.value.map(request => String(request.toId))
  ]

  return users.value.filter(user => {
    const id = String(user.id)

    return id !== myId &&
      !friendIds.includes(id) &&
      !pendingIds.includes(id) &&
      user.name?.toLowerCase().includes(searchQuery.value.trim().toLowerCase())
  })
})

async function readResponse(response) {
  const data = await response.json().catch(() => {
    throw new Error('The server returned an invalid response.')
  })

  if (!response.ok || !data.success) {
    throw new Error(data.message || 'Something went wrong.')
  }

  return data
}

async function loadFriends() {
  if (!currentUser) return

  loading.value = true
  error.value = ''

  try {
    const [playersResponse, friendsResponse] = await Promise.all([
      fetch(`${API_URL}/players`),
      fetch(`${API_URL}/friends/${currentUser.id}`)
    ])

    const [playersData, friendsData] = await Promise.all([
      readResponse(playersResponse),
      readResponse(friendsResponse)
    ])

    users.value = playersData.players || []
    friends.value = friendsData.friends || []
    receivedRequests.value = friendsData.received_requests || []
    sentRequests.value = friendsData.sent_requests || []

  } catch (err) {
    error.value = err.message || 'Could not load friends.'
  } finally {
    loading.value = false
  }
}

async function sendRequest(user) {
  feedback.value = ''
  error.value = ''

  try {
    const response = await fetch(`${API_URL}/friends/requests`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        sender_id: currentUser.id,
        receiver_id: user.id
      })
    })

    const data = await readResponse(response)

    feedback.value = data.message
    await loadFriends()

  } catch (err) {
    error.value = err.message || 'Could not send friend request.'
  }
}

async function acceptRequest(request) {
  feedback.value = ''
  error.value = ''

  try {
    const response = await fetch(
      `${API_URL}/friends/requests/${request.id}/accept`,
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

    const data = await readResponse(response)

    feedback.value = data.message
    await loadFriends()

  } catch (err) {
    error.value = err.message || 'Could not accept friend request.'
  }
}

async function rejectRequest(request) {
  feedback.value = ''
  error.value = ''

  try {
    const response = await fetch(
      `${API_URL}/friends/requests/${request.id}/reject`,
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

    const data = await readResponse(response)

    feedback.value = data.message
    await loadFriends()

  } catch (err) {
    error.value = err.message || 'Could not reject friend request.'
  }
}

function getRequestUser(userId) {
  return users.value.find(user =>
    String(user.id) === String(userId)
  )
}

function getUserKey(user) {
  return user.id
}

onMounted(loadFriends)
</script>

<template>
  <Navbar />

  <main class="friends-page">
    <div class="container">

      <!-- Header -->
      <div class="friends-header">
        <span class="section-label">YOUR COMMUNITY</span>
        <h1>Find Your <span>Friends</span></h1>
        <p>Connect with players and build your football community.</p>
      </div>

      <div v-if="!currentUser" class="empty-state">
        <h3>Please Login First</h3>
        <p>Login to find and add friends.</p>
        <RouterLink to="/login">Login Now</RouterLink>
      </div>

      <template v-else>

        <!-- Statistics -->
        <div class="friends-stats">
          <div class="stat-card">
            <i class="bi bi-people-fill"></i>
            <div>
              <strong>{{ myFriends.length }}</strong>
              <span>My Friends</span>
            </div>
          </div>

          <div class="stat-card">
            <i class="bi bi-person-plus-fill"></i>
            <div>
              <strong>{{ receivedRequests.length }}</strong>
              <span>Friend Requests</span>
            </div>
          </div>
        </div>

        <!-- Search -->
        <div class="search-box">
          <i class="bi bi-search"></i>
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search players by name, email, location, or position..."
          />
          <button
            v-if="searchQuery"
            type="button"
            class="clear-search"
            aria-label="Clear search"
            @click="searchQuery = ''"
          >
            <i class="bi bi-x-lg"></i>
          </button>
        </div>

        <p v-if="loading" class="loading-message">
          Loading players...
        </p>

        <p v-if="error" class="text-danger mb-3">
          {{ error }}
        </p>

        <p v-if="feedback" class="feedback-message">
          {{ feedback }}
        </p>

        <!-- Received Requests -->
        <section class="friends-section">
          <div class="section-heading">
            <div>
              <h2>Friend Requests</h2>
              <p>Accept or reject incoming requests</p>
            </div>
            <span>{{ receivedRequests.length }} Requests</span>
          </div>

          <div v-if="receivedRequests.length" class="players-grid">
            <div
              v-for="request in receivedRequests"
              :key="request.id"
              class="player-card"
            >
              <div class="player-avatar">
                {{ getRequestUser(request.fromId)?.name?.charAt(0).toUpperCase() || 'P' }}
              </div>

              <h3>
                {{ getRequestUser(request.fromId)?.name || 'Player' }}
              </h3>

              <span class="player-position">
                Wants to be your friend
              </span>

              <button
                class="add-btn"
                :disabled="loading"
                @click="acceptRequest(request)"
              >
                <i class="bi bi-check-circle"></i>
                Accept
              </button>

              <button
                class="remove-btn"
                :disabled="loading"
                @click="rejectRequest(request)"
              >
                <i class="bi bi-x-circle"></i>
                Reject
              </button>
            </div>
          </div>

          <div v-else class="empty-state">
            <i class="bi bi-inbox"></i>
            <h3>No Requests Yet</h3>
            <p>You don't have any incoming friend requests.</p>
          </div>
        </section>

        <!-- Sent Requests -->
        <section class="friends-section">
          <div class="section-heading">
            <div>
              <h2>Sent Requests</h2>
              <p>Requests waiting for approval</p>
            </div>
            <span>{{ sentRequests.length }} Pending</span>
          </div>

          <div v-if="sentRequests.length" class="players-grid">
            <div
              v-for="request in sentRequests"
              :key="request.id"
              class="player-card"
            >
              <div class="player-avatar">
                {{ getRequestUser(request.toId)?.name?.charAt(0).toUpperCase() || 'P' }}
              </div>

              <h3>
                {{ getRequestUser(request.toId)?.name || 'Player' }}
              </h3>

              <span class="player-position">
                Waiting for response
              </span>

              <span class="pending-label">
                <i class="bi bi-clock"></i>
                Pending
              </span>
            </div>
          </div>

          <div v-else class="empty-state">
            <h3>No Sent Requests</h3>
            <p>You haven't sent any friend requests.</p>
          </div>
        </section>

        <!-- My Friends -->
        <section class="friends-section">
          <div class="section-heading">
            <div>
              <h2>My Friends</h2>
              <p>Your accepted friends</p>
            </div>
            <span>{{ myFriends.length }} Friends</span>
          </div>

          <div v-if="myFriends.length" class="players-grid">
            <div
              v-for="friend in myFriends"
              :key="getUserKey(friend)"
              class="player-card"
            >
              <div class="player-avatar">
                {{ friend.name?.charAt(0).toUpperCase() || 'P' }}
              </div>

              <h3>{{ friend.name }}</h3>

              <span class="player-position">
                {{ friend.position || 'Football Player' }}
              </span>

              <span class="friend-label">
                <i class="bi bi-check-circle-fill"></i>
                Friend
              </span>
            </div>
          </div>

          <div v-else class="empty-state">
            <i class="bi bi-people"></i>
            <h3>No Friends Yet</h3>
            <p>Your accepted friends will appear here.</p>
          </div>
        </section>

        <!-- Discover Players -->
        <section class="friends-section">
          <div class="section-heading">
            <div>
              <h2>{{ searchQuery.trim() ? 'Search Results' : 'Discover Players' }}</h2>
              <p>
                {{ searchQuery.trim()
                  ? `${searchedPlayers.length} player(s) found`
                  : 'Send friend requests to other players'
                }}
              </p>
            </div>
          </div>

          <div
            v-if="(searchQuery.trim() ? searchedPlayers : suggestedFriends).length"
            class="players-grid"
          >
            <div
              v-for="player in (searchQuery.trim() ? searchedPlayers : suggestedFriends)"
              :key="getUserKey(player)"
              class="player-card"
            >
              <div class="player-avatar">
                {{ player.name?.charAt(0).toUpperCase() || 'P' }}
              </div>

              <h3>{{ player.name }}</h3>

              <span class="player-position">
                {{ player.position || 'Football Player' }}
              </span>

              <button
                v-if="getPlayerStatus(player) === 'available'"
                class="add-btn"
                :disabled="loading"
                @click="sendRequest(player)"
              >
                <i class="bi bi-person-plus"></i>
                Send Request
              </button>

              <span v-else-if="getPlayerStatus(player) === 'friend'" class="friend-label">
                <i class="bi bi-check-circle-fill"></i>
                Friend
              </span>

              <span v-else-if="getPlayerStatus(player) === 'sent'" class="pending-label">
                <i class="bi bi-clock"></i>
                Request Sent
              </span>

              <span v-else class="pending-label">
                <i class="bi bi-envelope"></i>
                Wants to Connect
              </span>
            </div>
          </div>

          <div v-else class="empty-state">
            <i class="bi bi-search"></i>
            <h3>No Players Found</h3>
            <p>
              Try another search or create another account.
            </p>
          </div>
        </section>

      </template>
    </div>
  </main>

  <Footer />
</template>

<style scoped>
.friends-page {
  min-height: 100vh;
  background: #101810;
  color: #fff;
  padding: 55px 0 80px;
}

.friends-header {
  margin-bottom: 35px;
}

.section-label {
  color: #39D353;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 2px;
}

.friends-header h1 {
  font-size: 38px;
  font-weight: 800;
  margin: 12px 0;
}

.friends-header h1 span {
  color: #39D353;
}

.friends-header p,
.section-heading p {
  color: #A7B3A8;
  font-size: 14px;
}

.friends-stats {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 220px));
  gap: 18px;
  margin-bottom: 25px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 15px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 12px;
  padding: 20px;
}

.stat-card i {
  color: #39D353;
  font-size: 27px;
}

.stat-card div {
  display: flex;
  flex-direction: column;
  gap: 5px;
}

.stat-card strong {
  font-size: 23px;
}

.stat-card span {
  color: #A7B3A8;
  font-size: 12px;
}

.search-box {
  display: flex;
  align-items: center;
  gap: 12px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 10px;
  padding: 0 17px;
  max-width: 550px;
  margin-bottom: 45px;
}

.search-box i {
  color: #39D353;
}

.search-box input {
  width: 100%;
  padding: 15px 0;
  background: transparent;
  border: none;
  outline: none;
  color: #fff;
}

.clear-search {
  flex: 0 0 auto;
  width: 32px;
  height: 32px;
  display: grid;
  place-items: center;
  border: 0;
  border-radius: 50%;
  background: #354438;
  color: #A7B3A8;
  cursor: pointer;
}

.friends-section {
  margin-bottom: 50px;
}

.section-heading {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 22px;
}

.section-heading h2 {
  font-size: 22px;
  font-weight: 800;
}

.section-heading span {
  color: #39D353;
  font-size: 13px;
}

.players-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 18px;
}

.player-card {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 13px;
  padding: 24px 15px;
  text-align: center;
}

.player-avatar {
  width: 65px;
  height: 65px;
  border-radius: 50%;
  background: #263329;
  color: #39D353;
  display: grid;
  place-items: center;
  font-size: 25px;
  font-weight: 800;
  margin: 0 auto 15px;
}

.player-card h3 {
  font-size: 15px;
  margin-bottom: 7px;
}

.player-position {
  display: block;
  color: #A7B3A8;
  font-size: 12px;
  margin-bottom: 18px;
}

.add-btn,
.remove-btn {
  width: 100%;
  padding: 11px;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 750;
  cursor: pointer;
  margin-top: 7px;
}

.add-btn {
  background: #39D353;
  color: #101810;
  border: none;
}

.add-btn:disabled,
.remove-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.remove-btn {
  background: transparent;
  color: #ff7777;
  border: 1px solid #d9534f;
}

.pending-label,
.friend-label {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  font-size: 12px;
  font-weight: 700;
  margin-top: 8px;
}

.pending-label {
  color: #e6bd57;
}

.friend-label {
  color: #39D353;
}

.empty-state {
  text-align: center;
  padding: 45px 20px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 12px;
}

.empty-state > i {
  font-size: 35px;
  color: #39D353;
}

.empty-state h3 {
  margin: 12px 0;
}

.empty-state p {
  color: #A7B3A8;
  font-size: 13px;
}

.empty-state a {
  display: inline-block;
  margin-top: 10px;
  color: #39D353;
}

.loading-message {
  color: #39D353;
  margin-bottom: 15px;
}

.feedback-message {
  color: #39D353;
  margin-bottom: 15px;
}

@media (max-width: 992px) {
  .players-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 576px) {
  .friends-header h1 {
    font-size: 29px;
  }

  .players-grid {
    grid-template-columns: 1fr;
  }

  .friends-stats {
    grid-template-columns: 1fr;
  }
}
</style>
