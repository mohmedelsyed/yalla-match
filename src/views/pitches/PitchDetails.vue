
<script setup>
import { ref, computed } from 'vue'
import { useRoute } from 'vue-router'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'

import pitch1 from '../../assets/images/images/pitch-1.jpg'
import pitch2 from '../../assets/images/images/pitch-2.jpg'
import pitch3 from '../../assets/images/images/pitch-3.jpg'

const route = useRoute()

const pitches = [
  {
    id: 1,
    name: 'Green Arena',
    location: 'New Cairo, Egypt',
    price: 500,
    rating: 4.9,
    reviews: 120,
    image: pitch1,
    description: 'A premium football pitch with professional grass, modern facilities and excellent lighting.',
    size: '5 vs 5',
    surface: 'Artificial Grass',
    facilities: ['Parking', 'Changing Rooms', 'Floodlights', 'Restrooms']
  },
  {
    id: 2,
    name: 'Elite Football',
    location: 'Nasr City, Egypt',
    price: 400,
    rating: 4.8,
    reviews: 95,
    image: pitch2,
    description: 'Enjoy your game in a comfortable and well-maintained football facility.',
    size: '7 vs 7',
    surface: 'Artificial Grass',
    facilities: ['Parking', 'Changing Rooms', 'Floodlights']
  },
  {
    id: 3,
    name: 'Champions Field',
    location: 'Damietta, Egypt',
    price: 350,
    rating: 4.7,
    reviews: 80,
    image: pitch3,
    description: 'A great place to play football with friends and enjoy every moment.',
    size: '5 vs 5',
    surface: 'Natural Grass',
    facilities: ['Parking', 'Restrooms', 'Floodlights']
  }
]

const pitch = computed(() =>
  pitches.find(item => item.id === Number(route.params.id))
)

const selectedDate = ref('')
const selectedTime = ref('')
const today = computed(() => {
  const date = new Date()
  const year = date.getFullYear()
  const month = String(date.getMonth() + 1).padStart(2, '0')
  const day = String(date.getDate()).padStart(2, '0')

  return `${year}-${month}-${day}`
})
const availableTimes = [
  '10:00 AM',
  '12:00 PM',
  '02:00 PM',
  '04:00 PM',
  '06:00 PM',
  '08:00 PM',
  '10:00 PM'
]

const bookingMessage = ref('')

function bookPitch() {
  if (!selectedDate.value || !selectedTime.value) {
    bookingMessage.value = 'Please select a date and time.'
    return
  }

  if (selectedDate.value < today.value) {
    bookingMessage.value = 'Please select a date that has not passed.'
    return
  }

  bookingMessage.value = `Booking request prepared for ${selectedDate.value} at ${selectedTime.value}.`
}
</script>

<template>
  <Navbar />

  <div v-if="pitch" class="pitch-details-page">
    <div class="container">
      <div class="details-header">
        <span class="section-label">PITCH DETAILS</span>
        <h1>{{ pitch.name }}</h1>
        <p><i class="bi bi-geo-alt"></i> {{ pitch.location }}</p>
      </div>

      <div class="row g-4">
        <div class="col-lg-8">
          <img :src="pitch.image" :alt="pitch.name" class="pitch-image" />

          <div class="details-card">
            <div class="rating">
              <i class="bi bi-star-fill"></i>
              {{ pitch.rating }}
              <span>({{ pitch.reviews }} Reviews)</span>
            </div>

            <h2>About This Pitch</h2>
            <p>{{ pitch.description }}</p>

            <div class="features">
              <div>
                <i class="bi bi-people"></i>
                <span>{{ pitch.size }}</span>
              </div>
              <div>
                <i class="bi bi-tree"></i>
                <span>{{ pitch.surface }}</span>
              </div>
            </div>

            <h3>Facilities</h3>
            <div class="facilities">
              <span v-for="facility in pitch.facilities" :key="facility">
                <i class="bi bi-check-circle-fill"></i>
                {{ facility }}
              </span>
            </div>
          </div>
        </div>

        <div class="col-lg-4">
          <div class="booking-card">
            <span class="price">{{ pitch.price }} EGP <small>/ hour</small></span>

            <h3>Book This Pitch</h3>

            <label>Select Date</label>
            <input
              v-model="selectedDate"
              type="date"
              lang="en-GB"
              :min="today"
            />

            <label>Select Time</label>
            <select v-model="selectedTime">
              <option value="">Choose a time</option>
              <option v-for="time in availableTimes" :key="time" :value="time">
                {{ time }}
              </option>
            </select>

            <button @click="bookPitch">Book Now</button>

            <p v-if="bookingMessage" class="booking-message">
              {{ bookingMessage }}
            </p>

            <small class="booking-note">
              <i class="bi bi-shield-check"></i>
              Secure booking experience
            </small>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div v-else class="not-found">
    <h2>Pitch Not Found</h2>
    <p>This pitch does not exist.</p>
    <RouterLink to="/pitches">Back to Pitches</RouterLink>
  </div>

  <Footer />
</template>

<style scoped>
.pitch-details-page {
  min-height: 100vh;
  background: var(--bg-primary);
  color: var(--text-primary);
  padding: 60px 0 90px;
}

.details-header {
  margin-bottom: 35px;
}

.section-label {
  color: var(--primary-color);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 2px;
}

.details-header h1 {
  font-size: 38px;
  font-weight: 800;
  margin: 12px 0;
}

.details-header p {
  color: var(--text-secondary);
}

.pitch-image {
  width: 100%;
  height: 420px;
  object-fit: cover;
  border-radius: 16px;
}

.details-card,
.booking-card {
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: 15px;
  padding: 28px;
  margin-top: 25px;
}

.rating {
  color: var(--primary-color);
  margin-bottom: 25px;
  font-weight: 700;
}

.rating span {
  color: var(--text-secondary);
  font-weight: 400;
}

.details-card h2,
.details-card h3 {
  font-weight: 700;
  margin-bottom: 15px;
}

.details-card p {
  color: var(--text-secondary);
  line-height: 1.8;
}

.features,
.facilities {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  margin: 25px 0;
}

.features div,
.facilities span {
  display: flex;
  align-items: center;
  gap: 9px;
  color: var(--text-secondary);
}

.features i,
.facilities i {
  color: var(--primary-color);
}

.booking-card {
  margin-top: 0;
  position: sticky;
  top: 25px;
}

.price {
  display: block;
  color: var(--primary-color);
  font-size: 26px;
  font-weight: 800;
  margin-bottom: 20px;
}

.price small {
  color: var(--text-secondary);
  font-size: 13px;
  font-weight: 400;
}

.booking-card h3 {
  font-size: 21px;
  font-weight: 700;
  margin-bottom: 25px;
}

.booking-card label {
  display: block;
  margin: 16px 0 8px;
  color: var(--text-secondary);
}

.booking-card input,
.booking-card select {
  width: 100%;
  padding: 13px;
  background: var(--bg-primary);
  color: white;
  border: 1px solid var(--border-color);
  border-radius: 8px;
  outline: none;
}

.booking-card button {
  width: 100%;
  margin-top: 22px;
  padding: 14px;
  background: var(--primary-color);
  color: #101810;
  border: none;
  border-radius: 8px;
  font-weight: 800;
}

.booking-card button:hover {
  background: var(--primary-hover);
}

.booking-message {
  color: var(--primary-color);
  margin-top: 15px;
  font-size: 13px;
}

.booking-note {
  display: block;
  text-align: center;
  color: var(--text-muted);
  margin-top: 18px;
}

.not-found {
  min-height: 65vh;
  display: grid;
  place-content: center;
  text-align: center;
  background: var(--bg-primary);
  color: white;
}

.not-found a {
  color: var(--primary-color);
}

@media (max-width: 768px) {
  .pitch-details-page {
    padding-top: 40px;
  }

  .details-header h1 {
    font-size: 30px;
  }

  .pitch-image {
    height: 260px;
  }

  .booking-card {
    position: static;
  }
}
</style>
