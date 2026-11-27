
<script setup>
import { ref, computed } from 'vue'
import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'

import pitch1 from '../../assets/images/images/pitch-1.jpg'
import pitch2 from '../../assets/images/images/pitch-2.jpg'

const bookings = ref([
  {
    id: 1,
    pitchName: 'Green Arena',
    location: 'New Cairo, Egypt',
    date: '2026-11-28',
    time: '08:00 PM',
    price: 500,
    status: 'Confirmed',
    image: pitch1
  },
  {
    id: 2,
    pitchName: 'Elite Football',
    location: 'Nasr City, Egypt',
    date: '2026-11-30',
    time: '06:00 PM',
    price: 400,
    status: 'Pending',
    image: pitch2
  }
])

const activeFilter = ref('All')

const filteredBookings = computed(() => {
  if (activeFilter.value === 'All') return bookings.value

  return bookings.value.filter(
    booking => booking.status === activeFilter.value
  )
})

function cancelBooking(id) {
  const confirmed = window.confirm('Are you sure you want to cancel this booking?')

  if (!confirmed) return

  bookings.value = bookings.value.filter(booking => booking.id !== id)
}
</script>

<template>
  <Navbar />

  <main class="bookings-page">
    <section class="bookings-header">
      <div class="container">
        <span class="section-label">YOUR FOOTBALL JOURNEY</span>
        <h1>My Bookings</h1>
        <p>Manage your pitch reservations and upcoming games.</p>
      </div>
    </section>

    <section class="container bookings-content">
      <div class="bookings-summary">
        <div class="summary-card">
          <i class="bi bi-calendar-check"></i>
          <div>
            <h3>{{ bookings.length }}</h3>
            <p>Total Bookings</p>
          </div>
        </div>

        <div class="summary-card">
          <i class="bi bi-check-circle"></i>
          <div>
            <h3>{{ bookings.filter(b => b.status === 'Confirmed').length }}</h3>
            <p>Confirmed</p>
          </div>
        </div>

        <div class="summary-card">
          <i class="bi bi-clock"></i>
          <div>
            <h3>{{ bookings.filter(b => b.status === 'Pending').length }}</h3>
            <p>Pending</p>
          </div>
        </div>
      </div>

      <div class="bookings-toolbar">
        <h2>Booking History</h2>

        <select v-model="activeFilter">
          <option value="All">All Bookings</option>
          <option value="Confirmed">Confirmed</option>
          <option value="Pending">Pending</option>
        </select>
      </div>

      <div v-if="filteredBookings.length" class="bookings-list">
        <div
          v-for="booking in filteredBookings"
          :key="booking.id"
          class="booking-card"
        >
          <img :src="booking.image" :alt="booking.pitchName" />

          <div class="booking-info">
            <div class="booking-title">
              <h3>{{ booking.pitchName }}</h3>
              <span :class="['status', booking.status.toLowerCase()]">
                {{ booking.status }}
              </span>
            </div>

            <p><i class="bi bi-geo-alt"></i> {{ booking.location }}</p>
            <div class="booking-meta">
              <span><i class="bi bi-calendar3"></i> {{ booking.date }}</span>
              <span><i class="bi bi-clock"></i> {{ booking.time }}</span>
              <strong>{{ booking.price }} EGP</strong>
            </div>
          </div>

          <button
            class="cancel-btn"
            @click="cancelBooking(booking.id)"
          >
            <i class="bi bi-x-circle"></i>
            Cancel
          </button>
        </div>
      </div>

      <div v-else class="empty-state">
        <i class="bi bi-calendar-x"></i>
        <h3>No Bookings Found</h3>
        <p>You don't have any bookings in this category.</p>
        <RouterLink to="/pitches">Explore Pitches</RouterLink>
      </div>
    </section>
  </main>

  <Footer />
</template>

<style scoped>
.bookings-page {
  min-height: 100vh;
  background: var(--bg-primary);
  color: var(--text-primary);
}

.bookings-header {
  padding: 85px 0 55px;
  text-align: center;
  background: linear-gradient(135deg, #1c261f, #101810);
}

.section-label {
  color: var(--primary-color);
  font-size: 13px;
  font-weight: 700;
  letter-spacing: 2px;
}

.bookings-header h1 {
  font-size: 42px;
  font-weight: 800;
  margin: 15px 0;
}

.bookings-header p {
  color: var(--text-secondary);
}

.bookings-content {
  padding-top: 45px;
  padding-bottom: 90px;
}

.bookings-summary {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
  margin-bottom: 45px;
}

.summary-card {
  display: flex;
  align-items: center;
  gap: 18px;
  padding: 25px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: 12px;
}

.summary-card > i {
  font-size: 30px;
  color: var(--primary-color);
}

.summary-card h3 {
  font-size: 25px;
  font-weight: 800;
  margin: 0;
}

.summary-card p {
  color: var(--text-secondary);
  margin: 5px 0 0;
}

.bookings-toolbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 15px;
  margin-bottom: 25px;
}

.bookings-toolbar h2 {
  font-size: 23px;
  font-weight: 700;
}

.bookings-toolbar select {
  background: var(--bg-secondary);
  color: white;
  border: 1px solid var(--border-color);
  border-radius: 8px;
  padding: 10px 15px;
}

.bookings-list {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.booking-card {
  display: flex;
  align-items: center;
  gap: 22px;
  padding: 18px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-color);
  border-radius: 13px;
}

.booking-card > img {
  width: 180px;
  height: 135px;
  object-fit: cover;
  border-radius: 9px;
}

.booking-info {
  flex: 1;
  min-width: 0;
}

.booking-title {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}

.booking-title h3 {
  font-size: 20px;
  font-weight: 700;
  margin: 0;
}

.status {
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 700;
}

.status.confirmed {
  color: var(--primary-color);
  background: #39d35320;
}

.status.pending {
  color: #f5c542;
  background: #f5c54220;
}

.booking-info p {
  color: var(--text-secondary);
  margin: 12px 0;
}

.booking-meta {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 18px;
  color: var(--text-secondary);
  font-size: 13px;
}

.booking-meta i,
.booking-info p i {
  color: var(--primary-color);
  margin-right: 5px;
}

.booking-meta strong {
  color: var(--primary-color);
  font-size: 16px;
}

.cancel-btn {
  background: transparent;
  color: #ff6868;
  border: 1px solid #ff6868;
  border-radius: 8px;
  padding: 10px 15px;
  white-space: nowrap;
}

.cancel-btn:hover {
  background: #ff6868;
  color: white;
}

.empty-state {
  text-align: center;
  padding: 70px 20px;
  color: var(--text-secondary);
}

.empty-state > i {
  font-size: 50px;
  color: var(--primary-color);
}

.empty-state h3 {
  color: white;
  margin: 18px 0 10px;
}

.empty-state a {
  display: inline-block;
  margin-top: 15px;
  color: var(--primary-color);
}

@media (max-width: 768px) {
  .bookings-summary {
    grid-template-columns: 1fr;
  }

  .booking-card {
    flex-direction: column;
    align-items: stretch;
  }

  .booking-card > img {
    width: 100%;
    height: 200px;
  }

  .bookings-toolbar {
    align-items: flex-start;
    flex-direction: column;
  }

  .bookings-header h1 {
    font-size: 32px;
  }
}
</style>
