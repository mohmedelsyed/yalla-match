<script setup>
import { ref, computed } from 'vue'
import PitchCard from '../../components/PitchCard.vue'

import pitch1 from '../../assets/images/images/pitch-1.jpg'
import pitch2 from '../../assets/images/images/pitch-2.jpg'
import pitch3 from '../../assets/images/images/pitch-3.jpg'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue' 

const searchQuery = ref('')
const selectedLocation = ref('All')
const sortBy = ref('default')

const pitches = ref([
  {
    id: 1,
    name: 'Green Arena',
    location: 'New Cairo, Egypt',
    price: 500,
    rating: 4.9,
    image: pitch1
  },
  {
    id: 2,
    name: 'Elite Football',
    location: 'Nasr City, Egypt',
    price: 400,
    rating: 4.8,
    image: pitch2
  },
  {
    id: 3,
    name: 'Champions Field',
    location: 'Damietta, Egypt',
    price: 350,
    rating: 4.7,
    image: pitch3
  }
])

const filteredPitches = computed(() => {
  let result = pitches.value.filter(pitch => {
    const matchesSearch =
      pitch.name.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      pitch.location.toLowerCase().includes(searchQuery.value.toLowerCase())

    const matchesLocation =
      selectedLocation.value === 'All' ||
      pitch.location.includes(selectedLocation.value)

    return matchesSearch && matchesLocation
  })

  if (sortBy.value === 'low') {
    result.sort((a, b) => a.price - b.price)
  } else if (sortBy.value === 'high') {
    result.sort((a, b) => b.price - a.price)
  } else if (sortBy.value === 'rating') {
    result.sort((a, b) => b.rating - a.rating)
  }

  return result
})
</script>

<template>
  <Navbar/>
  <div class="pitches-page">
    <section class="pitches-header">
      <div class="container">
        <span class="section-label">FIND YOUR PLAYGROUND</span>
        <h1>Explore Football Pitches</h1>
        <p>Find the perfect pitch and get ready for your next game.</p>
      </div>
    </section>

    <section class="container pitches-content">
      <div class="filter-bar">
        <div class="search-box">
          <i class="bi bi-search"></i>
          <input
            v-model="searchQuery"
            type="text"
            placeholder="Search by pitch name or location..."
          />
        </div>

        <select v-model="selectedLocation">
          <option value="All">All Locations</option>
          <option value="New Cairo">New Cairo</option>
          <option value="Nasr City">Nasr City</option>
          <option value="Damietta">Damietta</option>
        </select>

        <select v-model="sortBy">
          <option value="default">Sort By</option>
          <option value="low">Price: Low to High</option>
          <option value="high">Price: High to Low</option>
          <option value="rating">Highest Rating</option>
        </select>
      </div>

      <div class="results-info">
        <h3>Available Pitches</h3>
        <span>{{ filteredPitches.length }} Pitches Found</span>
      </div>

      <div v-if="filteredPitches.length" class="row g-4">
        <div
          v-for="pitch in filteredPitches"
          :key="pitch.id"
          class="col-lg-4 col-md-6"
        >
          <PitchCard :pitch="pitch" />
        </div>
      </div>

      <div v-else class="empty-state">
        <i class="bi bi-search"></i>
        <h4>No Pitches Found</h4>
        <p>Try changing your search or filters.</p>
      </div>
    </section>
  </div>
  <Footer/>

</template>

<style scoped>
.pitches-page {
  min-height: 100vh;
  background: var(--bg-primary);
  color: var(--text-primary);
}

.pitches-header {
  padding: 100px 0 55px;
  background: linear-gradient(135deg, #1c261f, #101810);
  text-align: center;
}

.section-label {
  color: var(--primary-color);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 2px;
}

.pitches-header h1 {
  font-size: clamp(32px, 5vw, 48px);
  font-weight: 800;
  margin: 15px 0;
}

.pitches-header p {
  color: var(--text-secondary);
  margin: 0;
}

.pitches-content {
  padding-top: 45px;
  padding-bottom: 90px;
}

.filter-bar {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr;
  gap: 15px;
  margin-bottom: 40px;
}

.search-box,
.filter-bar select {
  min-height: 52px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: 10px;
  color: var(--text-primary);
}

.search-box {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 0 16px;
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
  padding: 0 14px;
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

.results-info h3 {
  font-size: 22px;
  font-weight: 700;
  margin: 0;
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

.empty-state h4 {
  color: white;
  margin-top: 18px;
}

@media (max-width: 768px) {
  .filter-bar {
    grid-template-columns: 1fr;
  }

  .pitches-header {
    padding: 75px 0 40px;
  }

  .results-info {
    gap: 10px;
    flex-wrap: wrap;
  }
}
</style>