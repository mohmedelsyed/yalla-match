<script setup>

import { RouterLink } from 'vue-router'
import { ref } from 'vue'

import Navbar from '../../components/Navbar.vue'
import Footer from '../../components/Footer.vue'

const stats = [
  {
    title: 'Total Pitches',
    value: '3',
    icon: 'bi-dribbble',
    color: 'green'
  },
  {
    title: 'Total Bookings',
    value: '28',
    icon: 'bi-calendar-check',
    color: 'blue'
  },
  {
    title: 'Pending Bookings',
    value: '5',
    icon: 'bi-clock-history',
    color: 'orange'
  },
  {
    title: 'Total Revenue',
    value: '12,500 EGP',
    icon: 'bi-wallet2',
    color: 'purple'
  }
]

// Default pitches
const defaultPitches = [
  {
    id: 1,
    name: 'Champions Arena',
    location: 'New Damietta',
    price: 500,
    status: 'Active',
    bookings: 12
  },
  {
    id: 2,
    name: 'Green Field',
    location: 'Damietta City',
    price: 400,
    status: 'Active',
    bookings: 9
  },
  {
    id: 3,
    name: 'Football Stars',
    location: 'Ras El Bar',
    price: 600,
    status: 'Inactive',
    bookings: 7
  }
]

// Read saved pitches from LocalStorage
let savedPitches = []

try {
  savedPitches = JSON.parse(
    localStorage.getItem('managerPitches') || '[]'
  )
} catch (error) {
  savedPitches = []
}

// Combine default and new pitches
const pitches = ref([...defaultPitches, ...savedPitches])
function deletePitch(id) {
  const confirmed = confirm('Are you sure you want to delete this pitch?')

  if (!confirmed) return

  pitches.value = pitches.value.filter(
    pitch => pitch.id !== id
  )

  const saved = JSON.parse(
    localStorage.getItem('managerPitches') || '[]'
  )

  const updated = saved.filter(
    pitch => pitch.id !== id
  )

  localStorage.setItem('managerPitches', JSON.stringify(updated))
}

// Bookings
const bookings = [
  {
    id: 1001,
    player: 'Ahmed Mohamed',
    pitch: 'Champions Arena',
    date: 'Nov 28, 2026',
    time: '06:00 PM',
    status: 'Pending'
  },
  {
    id: 1002,
    player: 'Omar Ali',
    pitch: 'Green Field',
    date: 'Nov 28, 2026',
    time: '08:00 PM',
    status: 'Confirmed'
  },
  {
    id: 1003,
    player: 'Mahmoud Hassan',
    pitch: 'Football Stars',
    date: 'Nov 29, 2026',
    time: '05:00 PM',
    status: 'Pending'
  }
]
</script>

<template>
  <Navbar />

  <main class="manager-dashboard">
    <div class="container">

      <!-- Header -->
      <section class="dashboard-header">
        <div>
          <span class="section-label">VENUE MANAGEMENT</span>
          <h1>Manager <span>Dashboard</span></h1>
          <p>Manage your pitches, bookings and business performance.</p>
        </div>

        <div class="manager-badge">
          <i class="bi bi-building"></i>
          Venue Manager
        </div>
      </section>

      <!-- Statistics -->
      <section class="stats-grid">
        <div v-for="stat in stats" :key="stat.title" class="stat-card">
          <div class="stat-icon" :class="stat.color">
            <i class="bi" :class="stat.icon"></i>
          </div>

          <div>
            <span>{{ stat.title }}</span>
            <h2>{{ stat.value }}</h2>
          </div>
        </div>
      </section>

      <!-- Pitches -->
      <section class="dashboard-section">
        <div class="section-heading">
          <div>
            <h2>My Pitches</h2>
            <p>Manage your football pitches</p>
          </div>

          <RouterLink to="/manager/add-pitch" class="primary-btn">
            <i class="bi bi-plus-lg"></i>
            Add New Pitch
          </RouterLink>
        </div>

        <div class="pitches-grid">
          <div v-for="pitch in pitches" :key="pitch.id" class="pitch-card">
            <div class="pitch-top">
              <div class="pitch-icon">
                <i class="bi bi-dribbble"></i>
              </div>

              <span class="status" :class="pitch.status.toLowerCase()">
                {{ pitch.status }}
              </span>
            </div>

            <h3>{{ pitch.name }}</h3>

            <p class="pitch-location">
              <i class="bi bi-geo-alt"></i>
              {{ pitch.location }}
            </p>

            <div class="pitch-info">
              <div>
                <strong>{{ pitch.price }} EGP</strong>
                <span>Per Hour</span>
              </div>

              <div>
                <strong>{{ pitch.bookings }}</strong>
                <span>Bookings</span>
              </div>
            </div>

            <div class="pitch-actions">
              <RouterLink :to="`/manager/manage-pitch/${pitch.id}`" class="manage-btn">
                Manage Pitch
                <i class="bi bi-arrow-right"></i>
              </RouterLink>

              <button class="delete-btn" @click="deletePitch(pitch.id)">
                <i class="bi bi-trash3"></i>
                Delete
              </button>
            </div>
          </div>
        </div>
      </section>

      <!-- Recent Bookings -->
      <section class="dashboard-section">
        <div class="section-heading">
          <div>
            <h2>Recent Bookings</h2>
            <p>Latest reservations from players</p>
          </div>

          <span class="booking-count">
            {{ bookings.length }} Bookings
          </span>
        </div>

        <div class="table-wrapper">
          <table class="bookings-table">
            <thead>
              <tr>
                <th>Player</th>
                <th>Pitch</th>
                <th>Date</th>
                <th>Time</th>
                <th>Status</th>
              </tr>
            </thead>

            <tbody>
              <tr v-for="booking in bookings" :key="booking.id">
                <td>{{ booking.player }}</td>
                <td>{{ booking.pitch }}</td>
                <td>{{ booking.date }}</td>
                <td>{{ booking.time }}</td>
                <td>
                  <span class="booking-status" :class="booking.status.toLowerCase()">
                    {{ booking.status }}
                  </span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

    </div>
  </main>

  <Footer />
</template>

<style scoped>

.manager-dashboard {
  min-height: 100vh;
  background: #101810;
  color: #fff;
  padding: 55px 0 80px;
}

.dashboard-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 20px;
  margin-bottom: 40px;
}

.section-label {
  color: #39D353;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 2px;
}

.dashboard-header h1 {
  font-size: 38px;
  font-weight: 800;
  margin: 12px 0;
}

.dashboard-header h1 span {
  color: #39D353;
}

.dashboard-header p,
.section-heading p {
  color: #A7B3A8;
  font-size: 14px;
}

.manager-badge {
  display: flex;
  align-items: center;
  gap: 10px;
  background: #1C261F;
  border: 1px solid #354438;
  color: #39D353;
  padding: 12px 18px;
  border-radius: 10px;
  font-size: 13px;
  font-weight: 700;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 18px;
  margin-bottom: 55px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 22px;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 13px;
}

.stat-icon {
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  border-radius: 10px;
  font-size: 22px;
}

.stat-icon.green {
  background: #39D35320;
  color: #39D353;
}

.stat-icon.blue {
  background: #3498db20;
  color: #3498db;
}

.stat-icon.orange {
  background: #f39c1220;
  color: #f39c12;
}

.stat-icon.purple {
  background: #9b59b620;
  color: #bb83dc;
}

.stat-card span {
  display: block;
  color: #A7B3A8;
  font-size: 12px;
}

.stat-card h2 {
  font-size: 22px;
  margin: 6px 0 0;
}

.dashboard-section {
  margin-bottom: 55px;
}

.section-heading {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 15px;
  margin-bottom: 22px;
}

.section-heading h2 {
  font-size: 22px;
  font-weight: 800;
  margin-bottom: 7px;
}

.primary-btn {
  display: flex;
  align-items: center;
  gap: 9px;
  background: #39D353;
  color: #101810;
  border: none;
  padding: 12px 18px;
  border-radius: 8px;
  font-weight: 750;
  cursor: pointer;
  text-decoration: none;
}

.pitches-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 18px;
}

.pitch-card {
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 13px;
  padding: 22px;
}

.pitch-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 20px;
}

.pitch-icon {
  width: 45px;
  height: 45px;
  display: grid;
  place-items: center;
  border-radius: 10px;
  background: #263329;
  color: #39D353;
  font-size: 22px;
}

.status,
.booking-status {
  padding: 6px 10px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 700;
}

.status.active,
.booking-status.confirmed {
  background: #39D35320;
  color: #39D353;
}

.status.inactive {
  background: #ff777720;
  color: #ff7777;
}

.booking-status.pending {
  background: #f39c1220;
  color: #f39c12;
}

.pitch-card h3 {
  font-size: 17px;
  margin-bottom: 10px;
}

.pitch-location {
  color: #A7B3A8;
  font-size: 12px;
  margin-bottom: 22px;
}

.pitch-location i {
  color: #39D353;
  margin-right: 5px;
}

.pitch-info {
  display: flex;
  justify-content: space-between;
  border-top: 1px solid #354438;
  padding-top: 18px;
  margin-bottom: 18px;
}

.pitch-info div {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.pitch-info strong {
  font-size: 15px;
}

.pitch-info span {
  color: #A7B3A8;
  font-size: 11px;
}

.manage-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px;
  background: transparent;
  border: 1px solid #39D353;
  border-radius: 8px;
  color: #39D353;
  text-decoration: none;
  font-weight: 700;
  cursor: pointer;
}

.booking-count {
  color: #39D353;
  font-size: 13px;
}

.table-wrapper {
  overflow-x: auto;
  background: #1C261F;
  border: 1px solid #354438;
  border-radius: 12px;
}

.bookings-table {
  width: 100%;
  border-collapse: collapse;
  min-width: 650px;
}

.bookings-table th,
.bookings-table td {
  padding: 18px;
  text-align: left;
  border-bottom: 1px solid #354438;
  font-size: 13px;
}

.bookings-table th {
  color: #A7B3A8;
  font-weight: 600;
}

.bookings-table td {
  color: #fff;
}

.bookings-table tbody tr:last-child td {
  border-bottom: none;
}


.pitch-actions {
  display: flex;
  gap: 10px;
  margin-top: 15px;
}

.pitch-actions .manage-btn {
  flex: 1;
}

.delete-btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 7px;
  padding: 10px 14px;
  background: #3a1d20;
  color: #ff6b6b;
  border: 1px solid #71343a;
  border-radius: 8px;
  font-weight: 700;
  cursor: pointer;
}

.delete-btn:hover {
  background: #71343a;
  color: white;
}

@media (max-width: 992px) {
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }

  .pitches-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 576px) {
  .dashboard-header {
    align-items: flex-start;
    flex-direction: column;
  }

  .dashboard-header h1 {
    font-size: 29px;
  }

  .stats-grid,
  .pitches-grid {
    grid-template-columns: 1fr;
  }

  .section-heading {
    align-items: flex-start;
    flex-direction: column;
  }
}
</style>
