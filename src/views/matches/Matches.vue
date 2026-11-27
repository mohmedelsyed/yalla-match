

<script setup>
import { ref, computed } from 'vue'
import { RouterLink } from 'vue-router'

import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'
import MatchCard from '../../components/MatchCard.vue'

const searchQuery = ref('')
const selectedLocation = ref('All')
const selectedLevel = ref('All')
const sortBy = ref('default')

// Existing matches
const existingMatches = [
  {
    id: 1,
    title: 'Friday Night Match',
    location: 'New Cairo, Egypt',
    date: 'Friday, Nov 28',
    time: '08:00 PM',
    playersJoined: 8,
    maxPlayers: 10,
    level: 'Intermediate'
  },
  {
    id: 2,
    title: 'Weekend Football',
    location: 'Nasr City, Egypt',
    date: 'Saturday, Nov 29',
    time: '06:00 PM',
    playersJoined: 6,
    maxPlayers: 10,
    level: 'Beginner'
  },
  {
    id: 3,
    title: 'Champions Match',
    location: 'Damietta, Egypt',
    date: 'Sunday, Nov 30',
    time: '09:00 PM',
    playersJoined: 9,
    maxPlayers: 10,
    level: 'Advanced'
  },
  {
    id: 4,
    title: 'Friendly Football',
    location: 'Damietta, Egypt',
    date: 'Monday, Dec 1',
    time: '07:00 PM',
    playersJoined: 5,
    maxPlayers: 10,
    level: 'Beginner'
  },
  {
    id: 5,
    title: 'Night Football',
    location: 'New Cairo, Egypt',
    date: 'Tuesday, Dec 2',
    time: '10:00 PM',
    playersJoined: 7,
    maxPlayers: 10,
    level: 'Intermediate'
  },
  {
    id: 6,
    title: 'Pro Players Match',
    location: 'Nasr City, Egypt',
    date: 'Wednesday, Dec 3',
    time: '08:00 PM',
    playersJoined: 4,
    maxPlayers: 10,
    level: 'Advanced'
  }
]

// Load matches saved by users
const savedMatches = JSON.parse(
  localStorage.getItem('yalla_match_matches') || '[]'
)

// Combine existing and newly created matches
const matches = ref([
  ...savedMatches,
  ...existingMatches
])

// Search, filter and sort
const filteredMatches = computed(() => {
  let result = matches.value.filter(match => {
    const matchesSearch =
      (match.title || '').toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      (match.location || '').toLowerCase().includes(searchQuery.value.toLowerCase())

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

        <!-- Create Match Button -->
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

      <!-- Match Cards -->
      <div v-if="filteredMatches.length" class="row g-4">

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
