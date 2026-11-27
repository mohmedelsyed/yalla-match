
<script setup>
import { ref, computed } from 'vue'
import { RouterLink } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import { getCurrentUser, getUsers } from '../../data/auth.js'

const currentUser = getCurrentUser()
const users = ref(getUsers())
const searchQuery = ref('')

const myId = String(currentUser?.id ?? currentUser?.name ?? '')

const storageKey = `yalla_match_friends_${myId}`
const requestsKey = 'yalla_match_friend_requests'

const friendIds = ref(
  JSON.parse(localStorage.getItem(storageKey) || '[]')
)

const requests = ref(
  JSON.parse(localStorage.getItem(requestsKey) || '[]')
)

function getUserKey(user) {
  return String(user.id ?? user.name)
}

function saveRequests() {
  localStorage.setItem(requestsKey, JSON.stringify(requests.value))
}

function saveFriends() {
  localStorage.setItem(storageKey, JSON.stringify(friendIds.value))
}

const availableUsers = computed(() => {
  return users.value.filter(user =>
    getUserKey(user) !== myId
  )
})

const myFriends = computed(() => {
  return availableUsers.value.filter(user =>
    friendIds.value.includes(getUserKey(user))
  )
})

const receivedRequests = computed(() => {
  return requests.value.filter(request =>
    request.toId === myId && request.status === 'pending'
  )
})

const sentRequests = computed(() => {
  return requests.value.filter(request =>
    request.fromId === myId && request.status === 'pending'
  )
})

const suggestedFriends = computed(() => {
  return availableUsers.value.filter(user => {
    const id = getUserKey(user)

    const alreadyFriend = friendIds.value.includes(id)

    const hasRequest = requests.value.some(request =>
      request.status === 'pending' &&
      (
        (request.fromId === myId && request.toId === id) ||
        (request.fromId === id && request.toId === myId)
      )
    )

    return !alreadyFriend &&
      !hasRequest &&
      user.name?.toLowerCase().includes(searchQuery.value.toLowerCase())
  })
})

function sendRequest(user) {
  const receiverId = getUserKey(user)

  const alreadyExists = requests.value.some(request =>
    request.status === 'pending' &&
    (
      (request.fromId === myId && request.toId === receiverId) ||
      (request.fromId === receiverId && request.toId === myId)
    )
  )

  if (alreadyExists || friendIds.value.includes(receiverId)) return

  requests.value.push({
    id: Date.now(),
    fromId: myId,
    toId: receiverId,
    status: 'pending'
  })

  saveRequests()
}

function acceptRequest(request) {
  request.status = 'accepted'

  const senderId = request.fromId

  if (!friendIds.value.includes(senderId)) {
    friendIds.value.push(senderId)
    saveFriends()
  }

  const senderStorageKey = `yalla_match_friends_${senderId}`

  const senderFriends = JSON.parse(
    localStorage.getItem(senderStorageKey) || '[]'
  )

  if (!senderFriends.includes(myId)) {
    senderFriends.push(myId)
    localStorage.setItem(senderStorageKey, JSON.stringify(senderFriends))
  }

  saveRequests()
}

function rejectRequest(request) {
  request.status = 'rejected'
  saveRequests()
}

function getRequestUser(userId) {
  return users.value.find(user => getUserKey(user) === userId)
}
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
            placeholder="Search players by name..."
          />
        </div>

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

              <h3>{{ getRequestUser(request.fromId)?.name || 'Player' }}</h3>

              <span class="player-position">
                Wants to be your friend
              </span>

              <button
                class="add-btn"
                @click="acceptRequest(request)"
              >
                <i class="bi bi-check-circle"></i>
                Accept
              </button>

              <button
                class="remove-btn"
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

              <h3>{{ getRequestUser(request.toId)?.name || 'Player' }}</h3>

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
              <h2>Discover Players</h2>
              <p>Send friend requests to other players</p>
            </div>
          </div>

          <div v-if="suggestedFriends.length" class="players-grid">
            <div
              v-for="player in suggestedFriends"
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
                class="add-btn"
                @click="sendRequest(player)"
              >
                <i class="bi bi-person-plus"></i>
                Send Request
              </button>
            </div>
          </div>

          <div v-else class="empty-state">
            <i class="bi bi-search"></i>
            <h3>No Players Found</h3>
            <p>Try another search or create another account.</p>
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
