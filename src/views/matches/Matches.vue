
<script setup>
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'

import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import MatchCard from '../../components/MatchCard.vue'

const API_URL = 'http://127.0.0.1:5000'

const searchQuery = ref('')
const selectedLocation = ref('All')
const selectedLevel = ref('All')
const sortBy = ref('default')

const matches = ref([])
const isLoading = ref(true)
const errorMessage = ref('')

// Format date for display
function formatDate(dateValue) {
  if (!dateValue) return ''

  const [year, month, day] = dateValue.split('-').map(Number)
  const date = new Date(year, month - 1, day)

  return date.toLocaleDateString('en-US', {
    weekday: 'short',
    month: 'short',
    day: 'numeric'
  })
}

// Format time for display
function formatTime(timeValue) {
  if (!timeValue) return ''

  const [hours, minutes] = timeValue.split(':')
  const date = new Date()

  date.setHours(Number(hours), Number(minutes), 0, 0)

  return date.toLocaleTimeString('en-US', {
    hour: '2-digit',
    minute: '2-digit',
    hour12: true
  })
}

// Load matches from backend
async function loadMatches() {
  isLoading.value = true
  errorMessage.value = ''

  try {
    const response = await fetch(`${API_URL}/matches`)
    const data = await response.json()

    if (!response.ok || !data.success) {
      throw new Error(data.message || 'Failed to load matches.')
    }

    matches.value = (data.matches || []).map(match => ({
      ...match,
      date: formatDate(match.dateValue || match.date),
      time: formatTime(match.timeValue || match.time)
    }))

  } catch (error) {
    console.error('Load matches error:', error)
    errorMessage.value =
      error.message || 'Cannot connect to the server.'
  } finally {
    isLoading.value = false
  }
}

onMounted(() => {
  loadMatches()
})

// Search, filter and sort
const filteredMatches = computed(() => {
  let result = matches.value.filter(match => {
    const query = searchQuery.value.toLowerCase()

    const matchesSearch =
      (match.title || '').toLowerCase().includes(query) ||
      (match.location || '').toLowerCase().includes(query)

    const matchesLocation =
      selectedLocation.value === 'All' ||
      (match.location || '').includes(selectedLocation.value)

    const matchesLevel =
      selectedLevel.value === 'All' ||
      match.level === selectedLevel.value

    return matchesSearch && matchesLocation && matchesLevel
  })

  if (sortBy.value === 'available') {
    result.sort((a, b) =>
      (b.maxPlayers - b.playersJoined) -
      (a.maxPlayers - a.playersJoined)
    )
  }

  if (sortBy.value === 'full') {
    result.sort((a, b) =>
      (a.maxPlayers - a.playersJoined) -
      (b.maxPlayers - b.playersJoined)
    )
  }

  return result
})
</script>

<template>
  <Navbar />

  <main class="matches-page">

    <section class="matches-header">
      <div class="container">
        <span class="section-label">FIND YOUR TEAM</span>

        <h1>Discover Football Matches</h1>

        <p>
          Join a game, meet new players, and enjoy football together.
        </p>

        <RouterLink to="/create-match" class="create-match-btn">
          <i class="bi bi-plus-circle"></i>
          Create a Match
        </RouterLink>
      </div>
    </section>

    <section class="container matches-content">

      <!-- Filters -->
      <div class="filter-bar">

        <div class="search-box">
          <i class="bi bi-search"></i>

          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search matches or locations..."
          />
        </div>

        <select v-model="selectedLocation">
          <option value="All">All Locations</option>
          <option value="New Cairo">New Cairo</option>
          <option value="Nasr City">Nasr City</option>
          <option value="Damietta">Damietta</option>
          <option value="Alexandria">Alexandria</option>
          <option value="Giza">Giza</option>
        </select>

        <select v-model="selectedLevel">
          <option value="All">All Levels</option>
          <option value="Beginner">Beginner</option>
          <option value="Intermediate">Intermediate</option>
          <option value="Advanced">Advanced</option>
        </select>

        <select v-model="sortBy">
          <option value="default">Sort By</option>
          <option value="available">Most Available Slots</option>
          <option value="full">Almost Full</option>
        </select>

      </div>

      <!-- Results -->
      <div class="results-info">
        <h2>Available Matches</h2>
        <span>{{ filteredMatches.length }} Matches Found</span>
      </div>

      <!-- Loading -->
      <div v-if="isLoading" class="empty-state">
        <i class="bi bi-arrow-repeat loading-icon"></i>
        <h3>Loading Matches...</h3>
        <p>Please wait while we load available matches.</p>
      </div>

      <!-- Error -->
      <div v-else-if="errorMessage" class="empty-state">
        <i class="bi bi-exclamation-circle"></i>
        <h3>Something Went Wrong</h3>
        <p>{{ errorMessage }}</p>

        <button class="retry-btn" @click="loadMatches">
          Try Again
        </button>
      </div>

      <!-- Match Cards -->
      <div v-else-if="filteredMatches.length" class="row g-4">

        <div
          v-for="match in filteredMatches"
          :key="match.id"
          class="col-lg-4 col-md-6"
        >
          <MatchCard :match="match" />
        </div>

      </div>

      <!-- Empty State -->
      <div v-else class="empty-state">
        <i class="bi bi-search"></i>
        <h3>No Matches Found</h3>
        <p>Try changing your search or filters.</p>
      </div>

    </section>
  </main>

  <Footer />
</template>

<style scoped>
.matches-page {
  min-height: 100vh;
  background: var(--bg-primary);
  color: var(--text-primary);
}

.matches-header {
  padding: 85px 0 65px;
  text-align: center;
  background: linear-gradient(135deg, #1c261f, #101810);
}

.section-label {
  color: var(--primary-color);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 2px;
}

.matches-header h1 {
  font-size: clamp(32px, 5vw, 48px);
  font-weight: 800;
  margin: 15px 0;
}

.matches-header p {
  color: var(--text-secondary);
  margin-bottom: 25px;
}

.create-match-btn {
  display: inline-flex;
  align-items: center;
  gap: 9px;
  padding: 13px 22px;
  border-radius: 8px;
  background: var(--primary-color);
  color: #101810;
  font-weight: 700;
  text-decoration: none;
  transition: 0.3s;
}

.create-match-btn:hover {
  background: var(--primary-hover);
  transform: translateY(-3px);
}

.matches-content {
  padding-top: 45px;
  padding-bottom: 90px;
}

.filter-bar {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 1fr;
  gap: 14px;
  margin-bottom: 40px;
}

.search-box,
.filter-bar select {
  min-height: 52px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: 10px;
  color: white;
}

.search-box {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 15px;
}

.search-box i {
  color: var(--primary-color);
}

.search-box input {
  width: 100%;
  background: transparent;
  border: none;
  outline: none;
  color: white;
}

.search-box input::placeholder {
  color: var(--text-muted);
}

.filter-bar select {
  padding: 0 12px;
  outline: none;
}

.filter-bar select option {
  background: var(--bg-secondary);
}

.results-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 25px;
}

.results-info h2 {
  font-size: 23px;
  font-weight: 700;
}

.results-info span {
  color: var(--text-secondary);
  font-size: 14px;
}

.empty-state {
  text-align: center;
  padding: 70px 20px;
  color: var(--text-secondary);
}

.empty-state i {
  font-size: 45px;
  color: var(--primary-color);
}

.empty-state h3 {
  color: white;
  margin-top: 15px;
}

.loading-icon {
  animation: spin 1s linear infinite;
}

@keyframes spin {
  to {
    transform: rotate(360deg);
  }
}

.retry-btn {
  margin-top: 15px;
  padding: 10px 22px;
  border: none;
  border-radius: 8px;
  background: var(--primary-color);
  color: #101810;
  font-weight: 700;
  cursor: pointer;
}

@media (max-width: 992px) {
  .filter-bar {
    grid-template-columns: 1fr 1fr;
  }
}

@media (max-width: 576px) {
  .filter-bar {
    grid-template-columns: 1fr;
  }

  .matches-header {
    padding: 65px 0 45px;
  }

  .results-info {
    flex-wrap: wrap;
    gap: 10px;
  }
}
</style>
