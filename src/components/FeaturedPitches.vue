

<script setup>
import PitchCard from './PitchCard.vue'

import pitch1 from '../assets/images/images/pitch-1.jpg'
import pitch2 from '../assets/images/images/pitch-2.jpg'
import pitch3 from '../assets/images/images/pitch-3.jpg'

const pitches = [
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
]
</script>


<template>
  <section class="featured-section">
    <div class="container">

      <!-- Section Header -->
      <div class="section-header">

        <div>
          <span class="section-tag">DISCOVER YOUR NEXT GAME</span>
          <h2>Featured <span>Pitches.</span></h2>
          <p>Find the perfect place to play your next football match.</p>
        </div>

        <RouterLink to="/pitches" class="view-all">
          View All Pitches
          <i class="bi bi-arrow-right"></i>
        </RouterLink>

      </div>

      <!-- Pitches -->
      <div class="row g-4">

        <div
          class="col-lg-4 col-md-6"
          v-for="pitch in pitches"
          :key="pitch.id"
        >
          <PitchCard :pitch="pitch" />
        </div>

      </div>

    </div>
  </section>
</template>

<style scoped>
.featured-section {
  background: #101810;
  padding: 80px 0;
}

/* HEADER */

.section-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  gap: 20px;
  margin-bottom: 40px;
}

.section-tag {
  color: #39D353;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 2px;
}

.section-header h2 {
  color: #fff;
  font-size: 42px;
  font-weight: 900;
  margin: 12px 0;
}

.section-header h2 span {
  color: #39D353;
}

.section-header p {
  color: #A7B3A8;
  font-size: 15px;
  margin: 0;
}

/* VIEW ALL */

.view-all {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: #39D353;
  text-decoration: none;
  font-size: 14px;
  font-weight: 700;
  white-space: nowrap;
  transition: 0.3s ease;
}

.view-all:hover {
  color: #fff;
  transform: translateX(5px);
}

/* RESPONSIVE */

@media (max-width: 768px) {
  .featured-section {
    padding: 60px 0;
  }

  .section-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .section-header h2 {
    font-size: 34px;
  }
}

@media (max-width: 480px) {
  .section-header h2 {
    font-size: 29px;
  }
}
</style>
